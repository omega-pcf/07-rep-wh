# PEND-001 — what is closed, what is open, what waits

| Field | Value |
|---|---|
| **id** | `PEND-001` |
| **title** | Wave status of this repository: closed, open, blocked |
| **status** | live list |
| **date** | 2026-12-06 |
| **version** | 1.0 |

Living list — updated in place as waves close; dated reports elsewhere are
snapshots.

## Closed

| Item | Report / commits |
|---|---|
| Scaffold, identity, frontmatter, ledgers | `SCF-001` |
| Figure assets of the complete provenance (all three) | `RND-001`, `fix(figures)` |
| The 180 citation records and their per-row verification | `CIT-001`, `AUD-001` |
| Penrose quotation provenance and its split citation | `AUD-001`, `DEC-001` row 1, `fix(paper)`, `fix(citation)` |
| Class and bibliography conversion (cites now come out of the CSL JSON) | `MRG-001`, `refactor(class)`, `refactor(bibliography)` |
| The two DOI conflicts | `DEC-001` rows 2–3, `fix(citation): settle the two DOI conflicts with the register` |
| Figure generators wired and deterministic | `feat(figures)`, `docs/figures.md` |

## Blocked — waits on a quiet sibling

**Sibling propagation of the DOI settlement.** The authority pass also
settled what the sibling records should carry, and the fix's scope includes
them; execution waits because both sibling trees are dirty with an
in-flight family pipeline wave (14 modified paths in `06-law-instrument`,
19 in `05-kk-golden-throat`, both touching `scripts/build.ts`,
`scripts/generate_types.ts`, `scripts/shared-files.json`,
`scripts/types.ts`, `scripts/tasks/citation.ts` and a new
`scripts/metadata.ts`), so an edit there would mix with another session's
uncommitted work. Ready to apply, one record edit per repository, when
those trees are quiet:

| Repository | Record | Edit |
|---|---|---|
| `06-law-instrument` | `bhaskar2008` | add `"DOI": "10.4324/9780203090732"` and `"URL": "https://doi.org/10.4324/9780203090732"` with the explanatory note this repository's record now carries (register `issued 2013-01-28` = e-book publication date of the same 2008 first edition; T&F landing page “First Published 2008, eBook Published 27 January 2013”; no print-edition DOI, ISBN 9780415454940 absent from Crossref) |
| `06-law-instrument` | `boethius1867` | keep no DOI; append the no-DOI evidence note (Cornell/Project Euclid facsimile `10.3792/chmm/1424377201`, deposit created 2020-11-01, parent volume `10.3792/chmm/1424377199`; DataCite witnesses `10.11588/diglit.28456`, `10.11588/diglit.19722`, `10.7891/e-manuscripta-193194`, `10.7916/d8-zv47-tj16`) |
| `05-kk-golden-throat` | `Bha75` | keep no DOI — its record names the 1975 Leeds Books edition, which no DOI denotes; extend the note so it points at the e-book DOI of the 2008 edition with the same reasoning |

After each edit: `pnpm run csl:check`, `pnpm run validate`, then the
artifacts follow in their own `chore(build)` commit once that repository's
tree is quiet. Nothing is pushed in any of the three.

## Open

- **The regenerated `fig_background.pdf` differs from the delivered plate**
  (a few of the author's text-collision boxes resolve differently under the
  pinned environment's font metrics; the ledger is in `docs/figures.md`).
  Committed as the pipeline's output because a committed figure that the
  generator does not reproduce is the defect the family rule exists to
  prevent; the delivered plates stay in the round archive, recorded by
  sha256 in `RND-001`. If the author prefers his own render, the generators
  are unwired and the plates restored — one command, and this row closes.
