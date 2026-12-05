# Scaffold of 06-law-instrument: donor, method, layout and gate status

| Field | Value |
|---|---|
| **id** | `SCF-001` |
| **title** | Scaffold of 06-law-instrument: donor, method, layout and gate status |
| **status** | applied |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: this repository from its first commit through the scaffold, the
identity and the generated ledgers, created from the round delivered as
`articulo1_original.zip` (archive dated 2026-12-01, sha256
`b75ca7bfa95d9978fc5395586155e8106ecf02b4267b124792b944fb48290967`). No
remote is configured: nothing was pushed, no tag and no release exist, and
the repository has no Zenodo record.

## Decisions
> **Superseded in part:** the `rounds/` directory this report describes was removed from the repository on 2026-12-03 — see [RND-001](20261203_RND-001_rounds_removal.md); its provenance (the zip's sha256 and the receive commit) is recorded there.


| Question | Decision | Evidence |
|---|---|---|
| Scaffold method | `git init` plus `git archive <sha>` of the donor's tracked shell | a clone carries the donor's history and objects; `git archive` takes the tree of one commit with no history, no build artifact and no untracked file. An `rsync` of the donor's working tree would have carried its uncommitted state instead of a committed one. |
| Donor | `05-kkgt`, at `425e5e7`, its published line (`main` = `origin/main`) | last commits of the two latest siblings: 05-kkgt 2026-12-02, 02-odd-zeta 2026-12-01; 05-kkgt is also the reference repository of the witness and documentation apparatus |
| Carried over | pipeline, tooling, generic `docs/`, `LICENSE`, lockfile | 44 files; left behind: the donor's manuscript, figures, `citation.csl.json`, `CITATION.cff`, `build/`, `lean/`, `tests/`, its generated ledgers (`docs/counts.md`, `docs/witness-inventory.md`), its reports and specs, and its figure generators |
| Repository name | `06-law-instrument` (local folder, `package.json`, `CITATION.cff`, `pyproject.toml`, repository URL) | the operator's proposal; the sequence continues the family numbering |
| Manuscript language | the English source of the round is the build source at the root; the Spanish source stays in `rounds/v1/` | the English file is the later of the two (2026-12-01) and carries 199 `\bibitem` entries against 180 in the Spanish one; the manuscripts of the family are written in English |
| Round placement | `rounds/v1/` keeps the delivered tree, identified by the sha256 of its archive | the round is committed as delivered and never edited in place, so a later round diffs against the commit that says *add manuscript sources as received* |
| Page-1 date line | the family standard applied to the received `\date` (received date, last modified, version token) | `parity` and `selfcitations:check` read that line; the `\datename` label of the first field arrives with the class conversion |

## The delivered manuscript, measured

Measured on `main.tex` (the English source), with the received PDFs as
cross-check:

| Property | Value |
|---|---|
| Numbered sections / subsections | 7 / 24 |
| `\label` anchors | 42 |
| Displayed equations (`equation`, `align`, `\[ … \]`) | 0 |
| Inline math spans (`$…$`) | 215, mostly set symbols (`$S$`, `$R$`, `$U$`) |
| Figures | 1 environment, a TikZ triangle (`fig:triangulo`); `\includegraphics` = 0 |
| Tables | 5 environments (4 `longtable`), all inline |
| Bibliography | 199 `\bibitem`, 299 `\cite` in all forms (including `\cite[…]{…}`), 199 distinct cited keys |
| Cited key without an entry | 0 |
| Entry never cited | 0 — the bibitem set and the distinct cite-key set are the same 199 keys |
| Pages | 59 (received English PDF 59, received Spanish PDF 57) |

The round also ships its own analysis material — the extensive protocol, the
OpenAlex queries and results, the coding corpus of both lines and four
analysis figures under `rounds/v1/datos/`. Nothing under `rounds/` is
imported by `main.tex`: those figures are not manuscript figures, and the
repository registers no figure generator.

## Gate status

Run in the repository at the end of the scaffold; `pnpm run validate`
exits 0.

| Gate | Result |
|---|---|
| `pnpm run type-check` | exit 0 |
| `selfcitations:check` | `README.md regions match the rendered output and main.tex carries the clean vX.Y.Z token from package.json, inside \texttt{…}` |
| `parity` | `SPEC-004 contract holds: script keys present, exactly one version marker pair, committed token equals package.json's clean vX.Y.Z inside \texttt{…}` |
| `counts:check` | `0 marked region(s) and docs/counts.md match the measured values (testref.occurrences=0, testref.distinct=0, images.files=0)` |
| `inventory:check` | `docs/witness-inventory.md matches the measured census` |
| `manifest:check` | `23 shared files match scripts/shared-files.json (sha256); 10 documented exclusions` |
| `verify` (= `type-check`) | exit 0 |

Compile probe (the family Docker image, `latexmk -pdf` with the repository's
`.latexmkrc`, `SOURCE_DATE_EPOCH` from the commit): exit 0, `Output written
on build/main.pdf (59 pages)`, no line beginning with `!`, `There were
undefined references` absent, no `Citation … undefined`. The probe output
was removed; the rendered artifact of the pipeline is produced by
`pnpm run build` and committed as `chore(build)`.

## Pending waves

1. **Citations.** The 199 `\bibitem` entries become hand-written records of
   `citation.csl.json`, each DOI confirmed through donsetch against Crossref.
   `pnpm run build` is blocked until the file exists: `citation.ts` throws
   `Missing source: citation.csl.json`.
2. **Class conversion.** `article` → `amsart` with a biblatex bibliography,
   the `\datename` label of the received date, the address and e-mail blocks
   of the byline, `\subjclass` and `\keywords`. Per the family procedure this
   starts as a plan (a `MRG-001` merge report) rather than as an edit.
3. **Verification suite.** The round's scripts under `rounds/v1/datos/` are
   ported individually into `tests/`, each claim of the manuscript backed by
   a test; `verify:py` returns to `verify` when the suite exists.
4. **Figures.** None registered: `scripts/figures` carries the empty registry
   and `generate:figures` exits 0 with nothing to write. `docs/figures.md`
   joins the tree with the first figure.
5. **Lean.** The manuscript cites no Lean declaration, so there is no `lean/`
   directory and no `verify:lean` key.
6. **Publication.** No remote, no tag, no release, no Zenodo record (the
   `badge` region of the README is empty by design) and no website entry;
   each requires an explicit order.

## Commits

| Commit | Subject |
|---|---|
| `5b02ebe` | `chore: add manuscript sources as received` |
| `7253471` | `chore(scaffold): copy build pipeline shell from 05-kkgt` |
| `7433a1f` | `chore(layout): place received sources at their build paths` |
| `7fd4b21` | `feat(pipeline): set repository identity for 06-law-instrument` |
| `9337004` | `fix(frontmatter): set the page-1 date line with the version marker` |
| `05db013` | `chore(build): generate the ledgers of this repository` |
