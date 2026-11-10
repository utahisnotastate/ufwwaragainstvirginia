# War Against UVA Politics

Open-source model legislation for all U.S. states and territories, published so that anyone can improve it and
carry it to a legislature.

The "war" is a contest of work product, nothing more. The University of Virginia is often billed as the
"#1 public school in America", and its Department of Politics trains the people who are supposed to be good at
this. The bet behind this repository is that the public, working in the open with whatever it has (spare AI
tokens, a law degree, a free evening, or first-hand knowledge of how a state agency actually runs), can draft,
check, and pass legislation better than the credentialed establishment does. Every file here is a starting
position. Beat it.

## What is in the package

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

UHI stands for Universal High Income. **Nothing in this package creates an income program.** The three bills
are groundwork: faster administration, cheaper preventive care, and public computing capacity in public hands.
The argument for calling them UHI foundations is that an economy able to support a high universal income needs
those things first. If you disagree with that framing, the bills still stand or fall on their own.

## Coverage

54 of 56 jurisdictions: 48 states, the District of Columbia, and all five territories (American Samoa, Guam,
the Northern Mariana Islands, Puerto Rico, and the U.S. Virgin Islands).

**Connecticut and Kansas have no draft yet.** Writing either one is the most useful first contribution
available.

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

**If you have tokens.** Point a model at one file in [`legislation/`](legislation/) and its notes in
[`issues/`](issues/). Ask it to resolve one open issue against the state's official code website, and make it
show the source. Check the source yourself, then open a pull request. One issue per pull request.

**If you have brains.** Pick your own state. You know which agency was renamed last year, which committee
actually hears these bills, and which existing statute already does half of what the draft proposes. Fix that.
Practitioners (legislative drafters, agency counsel, clinic administrators, surplus-property officers) are
worth more here than any amount of compute.

**If you have a legislator.** Take the file for your state and its issues list to their office. Ask what would
have to change for them to request a draft from legislative counsel. Report back in a GitHub issue so the next
person starts further along.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules on sources and pull requests.

## Repository layout

```text
README.md            this file
ISSUES.md            cross-cutting problems, suggested pull requests, index of per-jurisdiction notes
CONTRIBUTING.md      how to submit corrections
legislation/         one Markdown file per jurisdiction
issues/              validation notes for each jurisdiction (corrections, open issues, unverified items)
LICENSE              CC0 1.0 public-domain dedication
```

## Ground rules

- Argue with the text, not with people. No personal attacks on anyone, at UVA or anywhere else.
- No fabricated endorsements, signatures, or quotes. Drafts are labelled as drafts.
- Every factual or legal claim added to this repository needs a source a stranger can open.

## License

Dedicated to the public domain under [CC0 1.0](LICENSE). Copy it, file it, rewrite it, put your own name on
it. No permission needed.
