#!/usr/bin/env python3
"""
Local Civic Verifier: a FastAPI + SQLite service that runs only on your own machine.

    pip install -r app/requirements.txt
    python3 -m app.local_civic_verifier            # serves http://127.0.0.1:8742
    python3 -m app.local_civic_verifier keygen     # makes an Ed25519 keypair for badges

Four tools:
  1. Dividend quote from proposals/income-tapered-dividend/bill.spec.json (an alternative design, not the Commonwealth Dividend Act in virginia-dividend/), with its marginal phase-out rate.
  2. Pricing-cliff scan of a seller's published tier table (sent as JSON; the server never
     fetches URLs, so there is no SSRF surface).
  3. ODC-1.0 badge signing and verification with Ed25519. Anyone with the published public key
     can verify a badge, but only the private-key holder can sign one.
  4. Filing tracker that computes deadlines the way each statute counts them.

Changes from the Batch 4 draft, each covered by tests/test_local_civic_verifier.py:
  - Badges: HMAC with a shared secret can't work for public verification. Whoever can verify
    can also forge, and the draft's hard-coded fallback key let anyone forge. Ed25519 fixes both.
    Every badge also says the covenant is not operational until the trust is formed with counsel.
  - Cliff scan: the draft flagged any >10% rise in total cost between rows, so a plain linear
    price (100 units for $100, 200 units for $200) showed as a "cliff". The scan now flags only
    the jump beyond what the previous average unit price explains.
  - Labels: "compliant_16cfr466" implied a rule that doesn't exist. Results now say they are
    measured against a *proposed* standard.
  - Deadlines: Virginia's 90 days runs from the close of public comment, not from filing.
    Clocks now come from specs/filing_clocks.json and chain from dates you record.
  - Exposure: binds to 127.0.0.1 and rejects requests with a non-local Host header (blocks DNS
    rebinding from web pages).
"""

import hashlib
import json
import math
import os
import sqlite3
import sys
from contextlib import asynccontextmanager, closing
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
BILL_SPEC = REPO_ROOT / "proposals" / "income-tapered-dividend" / "bill.spec.json"
CLOCKS_SPEC = REPO_ROOT / "specs" / "filing_clocks.json"
COVENANT_VERSION = "ODC-1.0"
COVENANT_STATUS = "draft: not operational until the trust is formed and reviewed by counsel"
RATE_BOUNDS = (0.25, 5.0)
DEFAULT_ALLOWED_HOSTS = ["127.0.0.1", "localhost"]


# ------------------------------------------------------------------ storage

def db_path() -> Path:
    return Path(os.environ.get("CIVIC_VERIFIER_DB", str(REPO_ROOT / "data" / "civic_verifier.sqlite3")))


def connect() -> sqlite3.Connection:
    path = db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


SCHEMA = """
CREATE TABLE IF NOT EXISTS pricing_audits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    seller_name TEXT NOT NULL,
    input_sha256 TEXT NOT NULL,
    tier_count INTEGER NOT NULL,
    cliff_count INTEGER NOT NULL,
    max_excess_pct REAL NOT NULL,
    findings_json TEXT NOT NULL,
    created_utc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS badges (
    badge_id TEXT PRIMARY KEY,
    payload_json TEXT NOT NULL,
    signature_hex TEXT NOT NULL,
    issued_utc TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dockets (
    id TEXT PRIMARY KEY,
    filed TEXT,
    status TEXT NOT NULL,
    note TEXT
);
CREATE TABLE IF NOT EXISTS docket_anchors (
    docket_id TEXT NOT NULL REFERENCES dockets(id) ON DELETE CASCADE,
    anchor TEXT NOT NULL,
    anchor_date TEXT NOT NULL,
    PRIMARY KEY (docket_id, anchor)
);
"""


def init_db() -> None:
    with closing(connect()) as conn, conn:
        conn.executescript(SCHEMA)
        for f in load_clocks()["filings"]:
            conn.execute("INSERT OR IGNORE INTO dockets (id, filed, status) VALUES (?, ?, ?)",
                         (f["id"], f.get("filed"), f.get("status", "filed")))


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ------------------------------------------------------------------ 1. dividend

def load_bill_spec(path: Path = BILL_SPEC) -> Tuple[dict, str]:
    try:
        raw = path.read_bytes()
        return json.loads(raw)["benefit_formula"], hashlib.sha256(raw).hexdigest()
    except (FileNotFoundError, KeyError, json.JSONDecodeError) as exc:
        # No silent fallback to built-in numbers: a quote must come from the spec on disk.
        raise RuntimeError(f"Cannot load dividend spec at {path}: {exc}") from exc


def evaluate_dividend(agi_usd: float, cfg: dict) -> Dict[str, Any]:
    if not math.isfinite(agi_usd) or agi_usd < 0:
        raise ValueError("AGI must be a finite, non-negative number")
    y0, w = float(cfg["y_start_usd"]), float(cfg["taper_width_usd"])
    d_max, d_min = float(cfg["d_max_usd"]), float(cfg["d_min_usd"])
    u = min(1.0, max(0.0, (agi_usd - y0) / w))
    dividend = d_min + (d_max - d_min) * 0.5 * (1.0 + math.cos(math.pi * u))
    rate = (d_max - d_min) * math.pi / (2.0 * w) * math.sin(math.pi * u) if 0.0 < u < 1.0 else 0.0
    cap = float(cfg["anti_cliff_max_marginal_clawback"])
    return {"agi_usd": round(agi_usd, 2), "dividend_usd": round(dividend, 2),
            "marginal_phaseout_per_dollar": round(rate, 6), "cap_per_dollar": cap,
            "within_cap": rate <= cap + 1e-12}


# ------------------------------------------------------------------ 2. pricing cliffs

def scan_pricing_tiers(seller_name: str, tiers: List[Dict[str, float]], threshold_pct: float = 10.0) -> Dict[str, Any]:
    """
    Flags a cliff where total cost rises by more than threshold_pct of the previous total
    beyond what the previous average unit price would predict:

        excess = (c2 - c1) - (u2 - u1) * (c1 / u1);  cliff if excess > threshold * c1

    A linear price gives excess = 0. A jump from 100 units at $50 to 101 units at $75 gives
    excess $24.50 against a $5.00 allowance, so it is a cliff.
    """
    if len(tiers) < 2:
        raise ValueError("At least two tiers are required")
    rows = sorted(({"usage_units": float(t["usage_units"]), "total_cost_usd": float(t["total_cost_usd"])} for t in tiers),
                  key=lambda t: t["usage_units"])
    for a, b in zip(rows, rows[1:]):
        if a["usage_units"] == b["usage_units"]:
            raise ValueError(f"Duplicate usage level {a['usage_units']}")
    cliffs, worst = [], 0.0
    for a, b in zip(rows, rows[1:]):
        u1, c1, u2, c2 = a["usage_units"], a["total_cost_usd"], b["usage_units"], b["total_cost_usd"]
        if u1 <= 0 or c1 <= 0:
            continue  # no baseline unit price to compare against
        excess = (c2 - c1) - (u2 - u1) * (c1 / u1)
        excess_pct = 100.0 * excess / c1
        worst = max(worst, excess_pct)
        if excess_pct > threshold_pct:
            cliffs.append({"from_units": u1, "to_units": u2, "from_cost_usd": round(c1, 2), "to_cost_usd": round(c2, 2),
                           "excess_usd": round(excess, 2), "excess_pct": round(excess_pct, 2)})
    canonical = json.dumps({"seller_name": seller_name.strip(), "tiers": rows}, sort_keys=True, separators=(",", ":"))
    return {"seller_name": seller_name.strip(), "input_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
            "tier_count": len(rows), "threshold_pct": threshold_pct, "cliff_count": len(cliffs),
            "max_excess_pct": round(worst, 2), "cliff_free_under_proposed_standard": not cliffs,
            "standard": "Proposed FTC rule in this repo's petition; not a law in force", "cliffs": cliffs}


# ------------------------------------------------------------------ 3. badges (Ed25519)

def _crypto():
    try:
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
        return serialization, Ed25519PrivateKey, Ed25519PublicKey
    except ImportError as exc:
        raise RuntimeError("Badge signing needs the 'cryptography' package: pip install cryptography") from exc


def generate_keypair(private_path: Path, public_path: Path) -> None:
    serialization, Priv, _ = _crypto()
    if private_path.exists():
        raise FileExistsError(f"{private_path} already exists; refusing to overwrite a signing key")
    key = Priv.generate()
    private_path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(private_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as fh:
        fh.write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    public_path.write_bytes(key.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))


def _load_private_key():
    serialization, _, _ = _crypto()
    path = os.environ.get("ODC_SIGNING_KEY_PATH")
    if not path:
        raise RuntimeError("Set ODC_SIGNING_KEY_PATH to the private key from 'keygen' to issue badges")
    return serialization.load_pem_private_key(Path(path).read_bytes(), password=None)


def _load_public_key(pem: Optional[str] = None):
    serialization, _, _ = _crypto()
    if pem is None:
        path = os.environ.get("ODC_PUBLIC_KEY_PATH")
        if not path:
            raise RuntimeError("Set ODC_PUBLIC_KEY_PATH, or pass public_key_pem, to verify badges")
        pem = Path(path).read_text()
    return serialization.load_pem_public_key(pem.encode())


def canonical_bytes(payload: dict) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def issue_badge(signatory_name: str, jurisdiction: str, rate_pct: float, spec_sha256: str) -> Dict[str, Any]:
    lo, hi = RATE_BOUNDS
    if not (lo <= rate_pct <= hi):
        raise ValueError(f"Contribution rate must be between {lo}% and {hi}%")
    payload = {"covenant_version": COVENANT_VERSION, "covenant_status": COVENANT_STATUS,
               "signatory_name": signatory_name.strip(), "jurisdiction": jurisdiction.upper(),
               "contribution_rate_pct": round(rate_pct, 4), "spec_sha256": spec_sha256, "issued_utc": now_utc()}
    sig = _load_private_key().sign(canonical_bytes(payload)).hex()
    return {"badge_id": f"{COVENANT_VERSION}-{hashlib.sha256(canonical_bytes(payload)).hexdigest()[:12].upper()}",
            "payload": payload, "signature_hex": sig, "algorithm": "Ed25519"}


def verify_badge(payload: dict, signature_hex: str, public_key_pem: Optional[str] = None) -> Dict[str, Any]:
    from cryptography.exceptions import InvalidSignature
    try:
        _load_public_key(public_key_pem).verify(bytes.fromhex(signature_hex), canonical_bytes(payload))
        valid = True
    except (InvalidSignature, ValueError):
        valid = False
    return {"signature_valid": valid, "covenant_operational": False,
            "note": "A valid signature shows the key holder issued this badge. The covenant itself is not yet operational."}


# ------------------------------------------------------------------ 4. filing tracker

def load_clocks(path: Path = CLOCKS_SPEC) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Cannot load {path}: {exc}") from exc


def milestones(filing: dict, anchors: Dict[str, date], today: date) -> List[Dict[str, Any]]:
    """Chains each step from its anchor. 'comment_close' is derived from the comment-period step."""
    known: Dict[str, Optional[date]] = {"filed": date.fromisoformat(filing["filed"]) if filing.get("filed") else None, **anchors}
    out = []
    for step in filing["steps"]:
        base, days = known.get(step["anchor"]), step["days_after"]
        due = base + timedelta(days=days) if base is not None and days is not None else None
        if due and step["anchor"] == "register_publication":
            known.setdefault("comment_close", due)
        if due and step["anchor"] == "fr_notice":
            known.setdefault("fr_comment_close", due)
        out.append({"step": step["name"], "binding": step["binding"], "source": step["source"],
                    "due": due.isoformat() if due else None,
                    "days_remaining": (due - today).days if due else None,
                    "waiting_on": None if due else step["anchor"]})
    return out


def docket_view(today: Optional[date] = None) -> List[Dict[str, Any]]:
    today = today or date.today()
    with closing(connect()) as conn:
        anchors: Dict[str, Dict[str, date]] = {}
        for r in conn.execute("SELECT docket_id, anchor, anchor_date FROM docket_anchors"):
            anchors.setdefault(r["docket_id"], {})[r["anchor"]] = date.fromisoformat(r["anchor_date"])
        status = {r["id"]: dict(r) for r in conn.execute("SELECT * FROM dockets")}
    return [{"id": f["id"], "filed": f.get("filed"), "status": status.get(f["id"], {}).get("status", f.get("status")),
             "note": status.get(f["id"], {}).get("note"),
             "milestones": milestones(f, anchors.get(f["id"], {}), today) if f.get("filed") else []}
            for f in load_clocks()["filings"]]


def record_anchor(docket_id: str, anchor: str, anchor_date: date) -> None:
    valid = {s["anchor"] for f in load_clocks()["filings"] if f["id"] == docket_id for s in f["steps"]} - {"filed", "comment_close"}
    if not valid:
        raise KeyError(docket_id)
    if anchor not in valid:
        raise ValueError(f"Anchor must be one of {sorted(valid)}")
    with closing(connect()) as conn, conn:
        conn.execute("INSERT OR REPLACE INTO docket_anchors VALUES (?, ?, ?)", (docket_id, anchor, anchor_date.isoformat()))


# ------------------------------------------------------------------ HTTP layer

def build_app():
    from fastapi import FastAPI, HTTPException
    from fastapi.middleware.trustedhost import TrustedHostMiddleware
    from fastapi.responses import HTMLResponse
    from pydantic import BaseModel, Field

    class Tier(BaseModel):
        usage_units: float = Field(..., ge=0, allow_inf_nan=False)
        total_cost_usd: float = Field(..., ge=0, allow_inf_nan=False)

    class ScanRequest(BaseModel):
        seller_name: str = Field(..., min_length=2, max_length=120)
        threshold_pct: float = Field(10.0, gt=0, le=100)
        tiers: List[Tier] = Field(..., min_length=2, max_length=10_000)

    class QuoteRequest(BaseModel):
        agi_usd: float = Field(..., ge=0, le=1e12, allow_inf_nan=False)

    class IssueRequest(BaseModel):
        signatory_name: str = Field(..., min_length=2, max_length=120)
        jurisdiction: str = Field("US-VA", pattern=r"^US-[A-Z]{2}$")
        contribution_rate_pct: float = Field(..., ge=RATE_BOUNDS[0], le=RATE_BOUNDS[1])

    class VerifyRequest(BaseModel):
        payload: Dict[str, Any]
        signature_hex: str = Field(..., pattern=r"^[0-9a-fA-F]{128}$")
        public_key_pem: Optional[str] = Field(None, max_length=2000)

    class AnchorRequest(BaseModel):
        anchor: str
        anchor_date: date

    @asynccontextmanager
    async def lifespan(_app) -> Iterator[None]:
        init_db()
        yield

    app = FastAPI(title="Local Civic Verifier", version="1.0.0", lifespan=lifespan)
    hosts = os.environ.get("CIVIC_ALLOWED_HOSTS")
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=hosts.split(",") if hosts else DEFAULT_ALLOWED_HOSTS)

    @app.get("/health")
    def health():
        _, sha = load_bill_spec()
        return {"status": "ok", "network_calls": False, "bill_spec_sha256": sha, "db": str(db_path())}

    @app.post("/api/v1/dividend/quote")
    def quote(req: QuoteRequest):
        cfg, sha = load_bill_spec()
        return {**evaluate_dividend(req.agi_usd, cfg), "spec_sha256": sha}

    @app.post("/api/v1/pricing/scan")
    def scan(req: ScanRequest):
        try:
            res = scan_pricing_tiers(req.seller_name, [t.model_dump() for t in req.tiers], req.threshold_pct)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc
        with closing(connect()) as conn, conn:
            cur = conn.execute("INSERT INTO pricing_audits (seller_name, input_sha256, tier_count, cliff_count, max_excess_pct, "
                               "findings_json, created_utc) VALUES (?, ?, ?, ?, ?, ?, ?)",
                               (res["seller_name"], res["input_sha256"], res["tier_count"], res["cliff_count"],
                                res["max_excess_pct"], json.dumps(res["cliffs"]), now_utc()))
            res["audit_id"] = cur.lastrowid
        return res

    @app.post("/api/v1/badges/issue")
    def issue(req: IssueRequest):
        _, sha = load_bill_spec()
        try:
            badge = issue_badge(req.signatory_name, req.jurisdiction, req.contribution_rate_pct, sha)
        except RuntimeError as exc:
            raise HTTPException(503, str(exc)) from exc
        with closing(connect()) as conn, conn:
            conn.execute("INSERT INTO badges VALUES (?, ?, ?, ?)",
                         (badge["badge_id"], json.dumps(badge["payload"]), badge["signature_hex"], badge["payload"]["issued_utc"]))
        return badge

    @app.post("/api/v1/badges/verify")
    def verify(req: VerifyRequest):
        try:
            return verify_badge(req.payload, req.signature_hex, req.public_key_pem)
        except RuntimeError as exc:
            raise HTTPException(503, str(exc)) from exc

    @app.get("/api/v1/dockets")
    def dockets():
        items = docket_view()
        return {"count": len(items), "dockets": items}

    @app.post("/api/v1/dockets/{docket_id}/anchors")
    def anchor(docket_id: str, req: AnchorRequest):
        try:
            record_anchor(docket_id, req.anchor, req.anchor_date)
        except KeyError as exc:
            raise HTTPException(404, f"Unknown docket {docket_id}") from exc
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc
        return {"ok": True}

    @app.get("/", response_class=HTMLResponse)
    def dashboard():
        return DASHBOARD_HTML

    return app


DASHBOARD_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Local Civic Verifier</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--ink:#1d2433;--muted:#5b6477;--line:#e3e6ec;--accent:#1565c0;--ok:#2e7d32;--warn:#c62828}
*{box-sizing:border-box}body{margin:0;font:15px/1.5 Roboto,system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--ink)}
header{background:var(--accent);color:#fff;padding:20px 24px}header h1{margin:0;font-size:20px;font-weight:500}header p{margin:4px 0 0;opacity:.85;font-size:13px}
main{max-width:960px;margin:24px auto;padding:0 16px;display:grid;gap:16px}
.card{background:var(--card);border-radius:8px;box-shadow:0 1px 3px rgba(0,0,0,.08),0 1px 2px rgba(0,0,0,.04);padding:20px 24px}
h2{margin:0 0 12px;font-size:16px;font-weight:500}.row{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
input,textarea{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:4px;min-width:180px}textarea{width:100%;min-height:90px;font-family:ui-monospace,monospace;font-size:13px}
button{font:inherit;font-weight:500;letter-spacing:.02em;text-transform:uppercase;font-size:13px;background:var(--accent);color:#fff;border:0;border-radius:4px;padding:10px 16px;cursor:pointer}
pre{background:#f1f3f6;border-radius:4px;padding:12px;overflow:auto;font-size:13px;margin:12px 0 0}
table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;padding:8px;border-bottom:1px solid var(--line)}th{color:var(--muted);font-weight:500}
.pill{display:inline-block;padding:2px 8px;border-radius:12px;font-size:12px;background:#e8eaf0}.due{color:var(--warn);font-weight:500}
</style></head><body>
<header><h1>Local Civic Verifier</h1><p>Runs only on 127.0.0.1. Makes no network calls.</p></header>
<main>
<section class="card"><h2>Filing deadlines</h2><div id="dk">Loading…</div></section>
<section class="card"><h2>Dividend quote: income-tapered alternative design (proposals/income-tapered-dividend)</h2><p style="color:var(--muted);margin:0 0 12px">Not the Commonwealth Dividend Act, which pays equal shares with no income test.</p>
<div class="row"><input id="agi" type="number" value="145000" step="1000" min="0" aria-label="Adjusted gross income"><button id="qb">Quote</button></div><pre id="qo">Enter an income and press Quote.</pre></section>
<section class="card"><h2>Pricing-cliff scan (proposed standard)</h2>
<textarea id="tiers" aria-label="Tier table JSON">[{"usage_units":100,"total_cost_usd":50},{"usage_units":101,"total_cost_usd":75},{"usage_units":200,"total_cost_usd":150}]</textarea>
<div class="row" style="margin-top:8px"><input id="seller" value="Example seller" aria-label="Seller name"><button id="sb">Scan</button></div><pre id="so">Paste a published tier table and press Scan.</pre></section>
</main>
<script>
const post=(u,b)=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(r=>r.json());
const show=(id,v)=>{document.getElementById(id).textContent=JSON.stringify(v,null,2)};
document.getElementById('qb').onclick=async()=>show('qo',await post('/api/v1/dividend/quote',{agi_usd:Number(document.getElementById('agi').value)}));
document.getElementById('sb').onclick=async()=>{let t;try{t=JSON.parse(document.getElementById('tiers').value)}catch(e){show('so',{error:'Tier table is not valid JSON'});return}
show('so',await post('/api/v1/pricing/scan',{seller_name:document.getElementById('seller').value,tiers:t}))};
fetch('/api/v1/dockets').then(r=>r.json()).then(d=>{const el=document.getElementById('dk');el.textContent='';
for(const k of d.dockets){const h=document.createElement('p');h.innerHTML='<b></b> <span class="pill"></span>';h.querySelector('b').textContent=k.id;h.querySelector('.pill').textContent=k.status;el.appendChild(h);
if(!k.milestones.length)continue;const t=document.createElement('table');t.innerHTML='<tr><th>Step</th><th>Due</th><th>Days left</th></tr>';
for(const m of k.milestones){const r=t.insertRow();r.insertCell().textContent=m.step;r.insertCell().textContent=m.due||('waiting on '+m.waiting_on);
const c=r.insertCell();c.textContent=m.days_remaining??'';if(m.days_remaining!==null&&m.days_remaining<=7)c.className='due'}el.appendChild(t)}});
</script></body></html>"""


try:
    app = build_app()
except ImportError:  # FastAPI not installed: core functions above remain importable
    app = None


def main(argv: List[str]) -> int:
    if argv[:1] == ["keygen"]:
        priv = Path(argv[1]) if len(argv) > 1 else REPO_ROOT / "data" / "odc_signing_key.pem"
        pub = priv.with_name("odc_public_key.pem")
        generate_keypair(priv, pub)
        print(f"Private key (keep secret, never commit): {priv}\nPublic key (publish this): {pub}")
        return 0
    if app is None:
        print("FastAPI is not installed: pip install -r app/requirements.txt", file=sys.stderr)
        return 1
    import uvicorn
    host = os.environ.get("CIVIC_BIND", "127.0.0.1")
    if host not in ("127.0.0.1", "::1", "localhost"):
        print(f"Refusing to bind to non-loopback address {host}", file=sys.stderr)
        return 1
    uvicorn.run(app, host=host, port=int(os.environ.get("CIVIC_PORT", "8742")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
