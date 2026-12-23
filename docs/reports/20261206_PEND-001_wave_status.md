# PEND-001 — what is closed, what is open, what waits

| Field | Value |
|---|---|
| **id** | `PEND-001` |
| **title** | Wave status of this repository: closed, open, blocked |
| **status** | live list |
| **date** | 2026-12-22 |
| **version** | 1.2 |

Living list — updated in place as waves close; dated reports elsewhere are
snapshots.

State of 2026-12-22, reconstructed from the tree: `v0.5.0` released and
pushed (`ahead=0`), `validate` green, the principal author's round and the
waves that followed it all inside the tag, and Zenodo carrying the
twelve-works abstract under concept `10.5281/zenodo.24948556`.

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
| Artifact reproducibility: the PDF now renders from the clean tree and rebuilds byte-identical (`git status` empty after a second build, token `v0.1.0-dev@548d9d2`, no `-dirty`) | `chore(build): re-render from the clean tree`, independent format review |
| Page 26 no longer breaks the bottom margin: `Float too large` = 0 (was 29.18 pt), caption inside the text block | `fix(float)` |
| README's figure claim now matches the registry and `docs/figures.md` | `docs(readme)` |
| **Sibling propagation of the DOI settlement** (both `06-law-instrument` records; the Bhaskar note in `05-kkgt`) — *was Blocked* | `4069a63` (06), `e73126b` (05) |
| **SPEC-006 phase 0 and the pre-wave pins**: `metadata` block in `package.json`, `scripts/metadata.ts`, its schema, `identity-parity` back in `validate` — *was Blocked* | `9599e98` |
| **The principal author's second provenance** (`Downloads/261217-rep-wp`, tex sha `e87b5dba…`) ported into the manuscript: twelve works in abstract and text, works 10 and 11 as new paragraphs with *Ledger* at 12, the two figure/text reorders (anamorphosis, Holly), the rewritten Limitations — five records added, 180 → 185 | `f0b5e93` |
| Abstract of `CITATION.cff` / `.zenodo.json` synced to the manuscript's twelve works | `660793c` |
| DEC-002 propagated from `08` | `d4f24e4` |
| **The `∞` of the PRL title is no longer dropped by the `.bib` emitter**: free-text payload carried verbatim, the F4/F5 emitter, protective brace groups on literal-list fields; the render reads `w₁₊∞ algebra …` and a regression test (`bibliography-fidelity`) now pins it | `2231c67`, `7857bdb`, `cdeb246` / `96433ec`, `21a4e37` / `bc93d43` |
| Page-1 `Received:` printed only while `metadata.receivedDate` is non-blank | `897fbef`, `ab46e7a`, `60857bd` |
| **`\subjclass[2020]`** — added between `\keywords` and `\maketitle` as `Primary 81T35, 83C45, 11M26; Secondary 68V20`; every code verified against the AMS MSC2020 database, and `81T60` discarded because it is supersymmetric quantum mechanics, not quantum gravity | decision 2026-12-22, `feat(paper)` |
| **The `fig_background` plate** — ruling: keep the pipeline's render; the delivered plate stays in the round archive by sha (`RND-001`) and the font-metric difference stays in the `docs/figures.md` ledger | decision 2026-12-22 |
| **`figura6_arbol_ultrametrico.py`** — not registered: the round's generator emits `fig_holly_en.tex`, the TikZ of Figure 6 that `main.tex` already inlines, so the figure stays inline (deterministic, no extra build step) | decision 2026-12-22 |

## Blocked — none as of 2026-12-17

**Sibling propagation of the DOI settlement — closed.** Both trees were
quiet when the wave ran: `06-law-instrument` `4069a63` settled both of its
records and `05-kkgt` `e73126b` extended the Bhaskar note; both commits
are pushed. What was applied:

| Repository | Record | Edit |
|---|---|---|
| `06-law-instrument` | `bhaskar2008` | add `"DOI": "10.4324/9780203090732"` and `"URL": "https://doi.org/10.4324/9780203090732"` with the explanatory note this repository's record now carries (register `issued 2013-01-28` = e-book publication date of the same 2008 first edition; T&F landing page “First Published 2008, eBook Published 27 January 2013”; no print-edition DOI, ISBN 9780415454940 absent from Crossref) |
| `06-law-instrument` | `boethius1867` | keep no DOI; append the no-DOI evidence note (Cornell/Project Euclid facsimile `10.3792/chmm/1424377201`, deposit created 2020-11-01, parent volume `10.3792/chmm/1424377199`; DataCite witnesses `10.11588/diglit.28456`, `10.11588/diglit.19722`, `10.7891/e-manuscripta-193194`, `10.7916/d8-zv47-tj16`) |
| `05-kkgt` | `Bha75` | keep no DOI — its record names the 1975 Leeds Books edition, which no DOI denotes; extend the note so it points at the e-book DOI of the 2008 edition with the same reasoning |

Both edits are committed in their own repositories and pushed: `06`'s
`4069a63` (both of its records) and `05-kkgt`'s `e73126b` (the Bhaskar
note).

**SPEC-006 phase 0 (the one-way metadata model) and the pre-wave pins —
closed.** `9599e98` (pushed) brought in the `metadata` block of
`package.json`, `scripts/metadata.ts`, its schema,
`scripts/tests/identity-parity.test.ts` and `PackageMetadata` in
`scripts/types.ts`, and moved the family's pinned files
(`docs/build-pipeline.md`, `scripts/build.ts`, `scripts/generate_types.ts`,
`scripts/schemas/README.md`, `scripts/tasks/citation.ts`,
`scripts/types.ts`, `scripts/shared-files.json`) off their pre-wave bytes.
`validate` runs `identity-parity` again — 45/45 green as of 2026-12-17,
with `bibliography-fidelity` in the same suite.

## Open

- **Figure generation costs ≈ 9 minutes.** Measured 2026-12-07 in a scratch
  copy with the repository's own venv: `background` **8:32** (488 s user,
  97 % cpu — CPU-bound, one core), `levels_clock` **1.5 s**, so
  `pnpm run generate:figures` ≈ 9 min and `build:full` / `release:dry-run`
  ≈ 10 min. The output is byte-identical to the committed figures even from
  a foreign directory (`3d868f75…`, `60e40164…`), so this is cost, not
  breakage, and it sits in the author's `figura1_background_v207.py` body,
  which the pipeline may not touch. Two ways out, both in the routing layer
  only: a freshness check that skips regeneration when the committed shas
  already match the sources, or documenting the cost in `docs/figures.md`.
- **`\subjclass[2020]{…}` is absent** from `main.tex` while `01`, `02`,
  `03`, `04` and `06` carry one (`05-kkgt` lacks it too), and
  neither `MRG-001` nor `SCF-001` records a decision to omit it. The
  independent format review flagged it as needing either the principal
  author's MSC 2020 codes or an explicitly recorded omission — a content
  decision, not a formatting one.
- **The regenerated `fig_background.pdf` differs from the delivered plate**
  (a few of the author's text-collision boxes resolve differently under the
  pinned environment's font metrics; the ledger is in `docs/figures.md`).
  Committed as the pipeline's output because a committed figure that the
  generator does not reproduce is the defect the family rule exists to
  prevent; the delivered plates stay in the round archive, recorded by
  sha256 in `RND-001`. If the author prefers his own render, the generators
  are unwired and the plates restored — one command, and this row closes.
