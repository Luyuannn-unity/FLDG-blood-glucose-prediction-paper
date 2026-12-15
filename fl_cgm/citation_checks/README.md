# Citation checks

One file per section of the paper. Each file lists every citation in that section, the sentence it sits in, the
claim it must carry, and what was seen in the source. The author ticks each one after checking it by hand.

Files: `introduction.md`, and later `results.md`, `discussion.md`, `methods.md`, `abstract.md`.

`ALL_CITATIONS.md` is one table of every citation in the paper (reference number, paper, our sentence, what we
say the paper says, the quote seen, fit). It is a snapshot of 2026-12-11, built from the section files above. When a
cited sentence changes, update the section file first, then the row in the table.

## Rules for every session that writes the paper

1. When you add, move or reword a cited sentence in `sections/<section>.tex`, update `citation_checks/<section>.md`
   in the same turn. No citation goes into the paper without an entry here.
2. Never add a reference from memory. Take the title, authors, journal, year, volume and pages from the Crossref
   API or the publisher's page. Read at least the abstract before you cite. Say which you did.
3. Each entry has these parts:
   - the sentence, word for word, with its line in the section file,
   - the key, a short reference and a link (DOI or arXiv),
   - **Carries**: the part of the sentence this citation must support,
   - **Evidence**: a short quote from the source (two sentences at most) and where it was seen
     (`abstract`, `full text`, `title only`, `earlier check`),
   - **Fit**: `good` (the quote says it), `loose` (related, does not say it outright), `check` (not confirmed),
   - a tick box for the author.
4. List claims that have no citation too, under "Claims without a citation".
5. A claim that rests on our own results points to the results file and line, under "Claims from our own results".
6. This folder is in a public repo. Short quotes only. No full abstracts, no per-patient numbers.
7. If a ticked sentence changes later, untick it and say what changed.

## Entry template

```
### N. Lxx  "The sentence as it stands in the paper."

**[bibkey]** First author et al., Journal Year. https://doi.org/...
- Carries: ...
- Evidence (abstract): "..."
- Fit: good | loose | check. Notes.
- [ ] checked by the author
```
