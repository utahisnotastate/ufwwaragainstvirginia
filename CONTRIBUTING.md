# Contributing

Corrections are the point of this repository. A one-line fix with a good source is a complete contribution.

## What to work on

1. Start with [ROADMAP.md](ROADMAP.md). The open legal questions and the unsourced figures in it are the
   highest-value work.
2. For the legacy three-bill drafts, open [ISSUES.md](ISSUES.md) for problems that affect every
   jurisdiction, and `issues/<jurisdiction>.md` for the one you know. Each open issue there already has a
   suggested pull request. These are accepted but are no longer the priority.
3. New legacy drafts (Connecticut and Kansas have none) are not needed.

## Rules for a pull request

- **One issue per pull request.** Small pull requests get reviewed; large ones sit.
- **Cite a primary source for every change of fact or law.** The legislature's own code site, the constitution,
  an agency page, or an official bill history. Put the URL in the pull request description. Secondary mirrors
  (Justia, Cornell LII) are acceptable when the official site has no stable link.
- **Update the notes.** When you fix an open issue, move it from "Open issues" to "Corrections applied" in
  `issues/<jurisdiction>.md`, with your source. When you find a new problem you cannot fix, add it under
  "Open issues" using the same format.
- **Say what you did not check.** If you changed a section number but did not confirm the enacting-clause
  format, say so.
- **Run the checks.** `python scripts/check_repo.py` from the repository root (CI runs it too). If you change
  an input in `virginia-dividend/fiscal_model.py`, paste its new output into `fiscal-model.md`; if you fix an
  open issue, update the counts in the [ISSUES.md](ISSUES.md) index. The checker fails until both agree.
- **Disclose AI assistance.** Using a model is welcome. State which one, and confirm that a human opened
  every cited source and read the passage relied on. Models invent section numbers with total confidence.

## Editorial standards

- Plain, professional language. No slogans inside bill text.
- Do not name current officeholders. Write "the Governor", "the committee chair". Offices outlast people.
- Never present anything as issued, signed, certified, or endorsed by an official or agency. Fiscal notes are
  "unofficial draft analysis" until a budget office produces one.
- Do not predict votes. "Is designed to draw bipartisan support" is fine; "will pass unanimously" is not.
- Bill text stays in fenced `text` blocks, following the jurisdiction's own drafting conventions (enacting
  clause, section numbering, effective-date rules).
- Keep the status banner at the top of every legislation file.

## Changing the policy itself

Changes to what a bill does, as opposed to how accurately it is drafted, need an issue first. Explain the
problem, propose the change, and give other contributors a chance to object. If the change should apply to
every jurisdiction, say so, and expect to be asked for model language that others can adapt.

## Conduct

Criticize drafts as hard as you like. Do not attack people. No harassment, no personal information about
anyone, no fabricated statements attributed to real people or institutions.

## License of contributions

By contributing you dedicate your contribution to the public domain under [CC0 1.0](LICENSE).
