# War Against UVA Politics

Open-source model legislation for all U.S. states and territories, published so that anyone can improve it and
carry it to a legislature.

The "war" is a contest of work product, nothing more. The University of Virginia is often billed as the
"#1 public school in America", and its Department of Politics trains the people who are supposed to be good at
this. The bet behind this repository is that the public, working in the open with whatever it has (spare AI
tokens, a law degree, a free evening, or first-hand knowledge of how a state agency actually runs), can draft,
check, and pass legislation better than the credentialed establishment does. Every file here is a starting
position. Beat it.

## Where this is going

The aim is Universal High Income: **a state-owned permanent fund that pays every resident an equal annual
dividend**, starting small and growing with the fund. Virginia goes first.

Honest numbers: funded by Virginia's data-centre electricity tax alone, the working draft pays about \$43 a
person at first and about \$75 after twenty years, and it takes \$600 million a year out of the general
fund. For about twenty years that is less than simply passing the tax through to residents would pay; what
the fund buys is a payment that outlasts the tax. A \$1,000 dividend would need about \$8.9 billion a year.
The first rung is small. It is also real, and nothing in the first release of this repository paid anyone
anything.

A bill announced for Virginia's 2027 session would return the same tax revenue to households as
electricity-bill credits. The [fiscal analysis](virginia-dividend/fiscal-model.md) compares the two side by
side.

**[ROADMAP.md](ROADMAP.md) is the plan.** It sets out the phases, the open legal questions, and what would
show the plan is failing. A working draft of the Virginia act is in
[`virginia-dividend/`](virginia-dividend/), with a fiscal model you can run, tests that check the model
against the bill's rules, a stress test, and a list of what is still unresolved. No lawyer has reviewed it
yet.

```bash
cd virginia-dividend
python fiscal_model.py                      # prints every table in the fiscal analysis
python -m unittest test_fiscal_model -v     # 17 checks; standard library only
```

## The legacy package

The first release contained the three-bill package below for 54 jurisdictions. It is kept, with its
validation notes, because the checking is useful and some pieces may be reused. It is no longer the plan.

Each jurisdiction gets the same three-bill package, adapted to its own code and constitution. The bills are
deliberately small, cheap, and hard to object to:

| Bill | What it does |
| --- | --- |
| **I. Permitting timelines and licensing reciprocity** | Gives state agencies a fixed review clock on routine commercial permits, with environmental, mining, building, and fire-safety permits carved out. Requires licensing boards to act within 30 days on applicants who already hold a clean license in another state. |
| **II. Rural preventive diagnostics** | Clarifies that non-invasive, point-of-care screening devices in community health centers, rural health clinics, and public health clinics do not trigger certificate-of-need or facility-licensing review, and directs Medicaid to set up reimbursement for that screening. |
| **III. Surplus public computing hardware** | Sends working servers, GPUs, and network gear retired by state agencies to community colleges, public universities, and rural schools before it is auctioned or scrapped. |

Each file also carries a context section, a draft transmittal memo, a section-by-section table, an unofficial
fiscal analysis, a draft companion executive order, and committee-routing notes.

### Why it is called "UHI"

UHI stands for Universal High Income. **Nothing in this legacy package creates an income program.** The three
bills were framed as groundwork: faster administration, cheaper preventive care, and public computing capacity
in public hands. Validation showed that much of that groundwork already exists in state law. The roadmap
therefore starts from the income itself.

## Coverage

The legacy package covers 54 of 56 jurisdictions: 48 states, the District of Columbia, and all five territories
(American Samoa, Guam, the Northern Mariana Islands, Puerto Rico, and the U.S. Virgin Islands).

Connecticut and Kansas have no legacy draft. They now have a different kind of draft instead: the
formula-transparency rule plus a capped dividend or rebate ([legislation/connecticut.md](legislation/connecticut.md),
[legislation/kansas.md](legislation/kansas.md)). The most useful contributions are still to the Virginia
dividend act and its fiscal model.

## Formula-transparency track

A second, smaller track asks agencies to publish the formulas they already use for credits and benefits, so
anyone can check the math and see where benefit cliffs fall. Petitions to the Virginia Department of Taxation
(Va. Code § 2.2-4007) and the FTC (16 C.F.R. § 1.31) were filed on December 16, 2026. Details, deadlines and
tools are in [docs/formula-transparency.md](docs/formula-transparency.md).

## How far to trust this

Not far, yet. Read this before you forward a file to anyone.

- The drafts were written by a large language model and have not been reviewed by a lawyer.
- On 2026-11-10 every file went through one validation pass that checked citations, section numbers, agency
  names, and session facts against public primary sources. What was fixed, what is still wrong, and what could
  not be checked is recorded per jurisdiction in [`issues/`](issues/).
- That pass was itself done with AI assistance and was partial. It applied 622 corrections and left 335 open
  issues (49 of them blocking) and 369 items it could not verify. Several official code sites block automated
  access, so some checks rest on mirror sites that may lag current law.
- A recurring finding: many states already have a licence-recognition law, a permit deadline, or a surplus
  computer programme, and in most states certificate-of-need review does not reach clinic screening devices.
  Where that is so, the notes say it, and the draft needs rethinking rather than polishing.
- Problems that affect every jurisdiction are in [ISSUES.md](ISSUES.md). Several are serious. Start there.
- Fiscal statements are unofficial estimates by contributors. No budget office has scored anything.
- Executive orders, memos, and governor's messages are proposed text. No official has written, signed, or
  endorsed any of it, and nobody named in these files is affiliated with this project.

This is not legal advice. A bill is ready to file when a legislator's own drafting office says it is.

## How to help: tokens or brains

**If you have tokens.** Take one row from the "Open legal questions" table in [ROADMAP.md](ROADMAP.md), or
one unsourced figure in it. Have a model research it against official sources and show them. Open the sources
yourself, then send a pull request. One question per pull request.

**If you have brains.** The roadmap needs people who know Virginia: state finance, the budget process,
benefits administration, legislative drafting. Tell us where the plan is wrong. If you know another state
well, say what its revenue source for a dividend fund would be.

**If you have a legislator.** Wait for the Virginia draft to pass outside review (Phase 3 of the roadmap).
Until then, the useful question for a legislator's office is what they would need to see before reading it.

Fixes to the legacy drafts are still accepted, one issue per pull request, using the notes in
[`issues/`](issues/).

See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules on sources and pull requests.

## Repository layout

```text
README.md            this file
ROADMAP.md           the plan: a Virginia dividend fund first, then other states
virginia-dividend/   working draft of the Virginia act, fiscal model, tests, and design notes
ISSUES.md            cross-cutting problems, suggested pull requests, index of per-jurisdiction notes
CONTRIBUTING.md      how to submit corrections
legislation/         one Markdown file per jurisdiction
issues/              validation notes for each jurisdiction (corrections, open issues, unverified items)
LICENSE              CC0 1.0 public-domain dedication
docs/                formula-transparency track overview and filing timeline
petitions/           the filed Virginia and FTC petitions (contact details redacted) and checklist
specs/               machine-readable formula, payout and filing-deadline specs
scripts/             checks for the specs, CT/KS mechanics, and a gated petition drafter
directory/           petition routes and ballot initiatives for 56 jurisdictions
proposals/           alternative designs kept for comparison (not the working draft)
app/                 local-only verifier web app (127.0.0.1)
covenant/            draft voluntary dividend contract (not operational)
tests/               pytest suite for all of the above
```

## Ground rules

- Argue with the text, not with people. No personal attacks on anyone, at UVA or anywhere else.
- No fabricated endorsements, signatures, or quotes. Drafts are labelled as drafts.
- Every factual or legal claim added to this repository needs a source a stranger can open.

## License

Dedicated to the public domain under [CC0 1.0](LICENSE). Copy it, file it, rewrite it, put your own name on
it. No permission needed.
