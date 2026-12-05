# PEND-001 — wave status of this repository

| Field | Value |
|---|---|
| **id** | `PEND-001` |
| **title** | Wave status: what is closed, what is open, what waits on an order |
| **status** | live list |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: the waves that carry this repository from the scaffold to a
releasable state. Rows are updated in place when a wave closes, and the
dated report of that wave records how it closed. A count is never a
decision: every open row names the gate that closes it or the person whose
word does.

| wave | subject | state | evidence |
|---|---|---|---|
| `SCF-001` | scaffold, identity, gates | **closed** | [20261202_SCF-001_scaffold_and_gate_status.md](20261202_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | the 199 reference records | **closed** | [20261202_CIT-001_199_record_verification.md](20261202_CIT-001_199_record_verification.md); `pnpm run csl:check` → 199 items, 0 errors, 0 warnings |
| `BLD-001` | the v0.1.0 artifacts | **closed** | `chore(build)` after each source change; 58 pages after the proofread, 0 `!`, 0 undefined citations or references in `build/main.log` |
| `MNT-001` | skill split and family documentation | **closed** | the family skill went 99,972 → 83,819 characters with three sections moved to its `references/`; `posted-content` corrected there and in the five siblings; the five-repository cardinal dropped from `docs/usage.md`, `docs/architecture.md`, `docs/citations.md` and `scripts/shared-files.json` of each sibling (commits `37cbf42`, `fc1120a`, `04ada1e`, `793f9e1`, `53be08d`) |
| `MRG-001` | class conversion | **W2 and W8 landed — committed and green; W4, W5 and W7 measured as not applicable** | [20261202_MRG-001_class_conversion_plan.md](20261202_MRG-001_class_conversion_plan.md): eight zones, eight conflict classes, eight waves with gates; W2 is the only wave that edits `main.tex` |
| `TST-001` | verification suite | **closed — harness, contract and all nine modules; 204 tests, one owner per claim** | [20261202_TST-001_reconnaissance_and_port_plan.md](20261202_TST-001_reconnaissance_and_port_plan.md): 15 scripts classified (4 PORT, 6 DEFER, 4 FIGURE, 1 SKIP), the `tests/` layout, the honest gaps and six findings that go to the author; the port does not wait on `MRG-001` — only the `\testref` anchors and the counts regions do |
| `FIG-001` | figures | **open — skipped; audit landed, no change recommended** | [20261202_AUD-001_no_figure_no_lean_genericness.md](20261202_AUD-001_no_figure_no_lean_genericness.md): every figure seam sits in a non-pinned file and every gate is already green, so the recommendation is to change later with the first real figure and propagate nothing now; the files a future change would touch are listed there |
| `LEAN-001` | Lean project | **not applicable today — audit landed, no change** | the manuscript cites no Lean declaration, so there is no `lean/` directory and no `verify:lean`; `AUD-001` measures the shape as standard against SPEC-004's declared composition and recommends no change on this side |
| `REL-001` | publication | **released and cited; only the website entry remains** | `v0.2.0` tagged, GitHub release published, Zenodo auto-published the record (version DOI `10.5281/zenodo.24850820`) and the all-versions DOI `10.5281/zenodo.24850819` is integrated from `package.json metadata.doi`: the README badge and citation block regenerated with it, `CITATION.cff` and `.zenodo.json` carrying it, and the title page quoting it in a `\thanks` line. Left: the omega-pcf.com entry |

## Carried pendings (measured, not decided)

- **The citation sets are exact.** The record ids, the `\bibitem` keys and
  the manuscript's 199 distinct `\cite` keys are one and the same set; an
  earlier count of nine uncited entries came from an extraction that
  ignored `\cite[…]{…}` and is withdrawn (the note is in `CIT-001`).
- **Two records still have no authority** — `programa` (a work in
  preparation) and `tamayo2009` (the publisher dates the edition not at
  all); they ride as **A4** and **A5** of `DEC-001`. The other three of the
  five were reached by a second pass and corrected (`hermite1858`,
  `hurwitz1898`, `sierra2009`), each with its scan named in `CIT-001`.
  `hessen351` carries no `issued` date either, since none exists.
- **Family wording still says five repositories** in files the manifest
  pins — `scripts/tasks/manifest.ts` (one line, after the family sync of
  2026-12-02 named all six in its own messages), five places of
  `docs/witness-contract.md` and two of `docs/witness-decisions.md` — and
  in the dated `docs/specs/` and `docs/reports/` of the siblings. A pinned
  file can only change with the port procedure (all repositories at once,
  then `pnpm run manifest` in each), so it is reported and not edited here.
- **A concurrent family sync landed here on 2026-12-02 at 19:17** —
  `chore(scripts): sync the family pipeline into 06`, `feat(build): skip
  csl validation when no csl file exists`, `chore(shared): sync the witness
  docs and repin the family manifest`, `chore(build): rebuild the pdf on
  the content epoch`: the content-derived build epoch, the preprint-notes
  task with its release hooks and manifest pin, the witness documents'
  text, and the skip that lets a repository without a citation source pass
  the schema gate. `pnpm run validate` was re-run after it and exits 0 with
  27 shared files pinned.
- **Six findings of the TST-001 reconnaissance belong to the principal
  author** (a caption contradicted by its own data, a stale shipped output,
  a script that no longer runs against the delivered data, a fixture trap
  of ±27 records, the "20 % subsample" measured at 18.4 % and 23.8 %, and
  a script that reproduces the discarded pass). They ride in `DEC-001`; the
  manuscript is never edited by us to agree with its data.
- **`docs/figures.md` joins the tree with the first figure**, and
- **The verification suite has landed**: the harness
- **The class conversion is done (MRG-001 W2) and the wave is closed
  (W8)**: `refactor(class)` and `refactor(bibliography)` put the manuscript
  on `amsart` + biblatex with the family frontmatter, the body proven
  byte-identical by an empty diff, 57 pages against 59, no overfull box
  where the delivered class had one, no undefined citation or reference,
  and the page-1 date and version line intact. Two validates ran green at
  rest and the artefacts were rebuilt with a quiet tree. What is left of
  the plan is his: **A1–A9** of `DEC-001`, of which `test_saturacion`
  waits on **A1**; `\subjclass` is **A3** and the concept DOI stays
  blocked until `REL-001`.
  (`tests/src/instrument/`), the contract checks and eight claim modules —
  estimates, relations, agreements, corpus and queries, Line-2 registry,
  territory, periods and status, cross-queries — with 198 tests green under
  `verify:py`, which `validate` runs. The five estimates that exact
  equality refused are asserted under the round's own rule (`comprobar`
  tolerance five; per-thousand from the published estimate), and a
  mutation in a scratch copy outside the repository fails them, so they are
  not vacuous. What is left of the wave: `test_saturacion`, waiting on
  **A1**, and the consolidation of the table parsers each module copied
  locally.
  `docs/counts.md` grows its counters with `TST-001`; both are named in
  `docs/README.md` as documents that arrive with the work that produces
  them.
