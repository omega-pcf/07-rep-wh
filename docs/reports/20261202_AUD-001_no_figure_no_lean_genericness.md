# AUD-001 — genericness of the adapter without an external figure and without a Lean project

| Field | Value |
|---|---|
| **id** | `AUD-001` |
| **title** | Genericness audit: how the family build adapter handles a repository with no external figure and no Lean project |
| **status** | report only — read-only audit; no change applied |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: this repository (empty figure registry, no `lean/`, one inline TikZ
diagram, `\includegraphics` = 0) against the five siblings and against the
declared composition of SPEC-004. Method: file reads, `grep`, `git log`,
`sha256sum` and read-only gate runs, with `git status --porcelain` before
and after every run to prove nothing was written. Measurement window
2026-12-02 19:04-19:18 CST. Nothing was edited or committed in any
repository.

## 1. Executive answer

1. **Skipping the figure work does not damage the adapter's genericness.** Every figure- or Lean-related site in `06` either rides on a seam that SPEC-004/`shared-files.json` explicitly declare per-repository, or is a documented absence. Measured: `pnpm run validate` in `06-law-instrument` = **exit 0**, all six parity-required script keys present, `git status` clean before and after.
2. **`06`'s shape is standard against SPEC-004's declared composition** (conditional `verify`, local `figures` mechanism, per-repository `counts.ts` — all declared) **and divergent against the siblings' inventory** in exactly four documented ways (no `lean/`, no tracked `images/`, no `docs/figures.md`, no Lean/figures README sections) — each already recorded in `SCF-001` §4.4–4.5 and `PEND-001` (`FIG-001` open, `LEAN-001` not applicable today).
3. **The real genericness debt found is unrelated to figures/Lean:** at 19:04, 6 of 26 manifest-pinned files were byte-divergent across the family (see §5). A concurrent wave was closing that debt during the audit (3 of 28 at 19:17, `06` pending 3 pins).
4. **Recommendation: change later with the first real figure (figure side), no change (Lean side), propagate nothing to the siblings now** — every candidate improvement is either already-sanctioned per-repository (0 pinned files, 0 ports) or pinned (6-repo port = 6 edits + 6 manifest refreshes + 6 gate runs = 18 operations for **zero** gate-state change).

---

## 2. Site-by-site evidence

Verdict vocabulary: **pass** = gate runs green in `06`; **no-op** = runs green but performs no figure/Lean work; **absent** = the key/file does not exist and no gate invokes it; **fail** = would exit non-zero (none found).

### 2.1 `package.json` script keys

| key | 01 | 02 | 03 | 04 | 05 | **06** | verdict in 06 |
|---|---|---|---|---|---|---|---|
| `figures` | `pnpm run generate:figures` | **shell guard**: `if [ -n "$(git ls-files images/)" ]; then …exit 1; fi; echo 'figures: no committed figures…'` | `pnpm run generate:figures` | `pnpm run generate:figures` | `pnpm run generate:figures` | `pnpm run generate:figures` | **no-op** (exit 0, empty registry) |
| `generate:figures` | `uv run python scripts/figures/main.py` | same | same | `bash scripts/figures/build.sh` | same | same | **no-op** (exit 0) |
| `generate:figures:list` | yes | yes | yes | absent | yes | yes | **pass** (`--list` → `Available figures:` exit 0) |
| `build:full` | `generate:figures && build` | same | same | same | same | same | **no-op then build** (figure step exit 0; full key *not executed* — it writes a PDF) |
| `verify:lean` | `cd lean && lake build` | `cd lean && lake build` | `cd lean && lake build [target]` | `cd lean && lake build` | `cd lean && lake build [target]` | **ABSENT** | **absent by declaration** (SPEC-004 §3: `verify:lean` "when it has a `lean/`"); no gate invokes it |
| `verify:py` | yes | yes | yes | **absent** (no Python suite) | yes | **absent** (no `tests/`) | absent, same rule as `04` |
| `verify` | `verify:py && verify:lean && type-check` | same | same | `verify:lean && type-check` | same | **`pnpm run type-check`** | **pass** (`tsc --noEmit` exit 0) |
| `validate` | `selfcitations:check && parity && counts:check && inventory:check && manifest:check && csl:check && verify` | identical in all six | identical | identical | identical | identical | **pass** (exit 0, see §2.9) |
| `preprint-notes(:check)` | yes | yes | yes | yes | yes | added by the 19:14 wave (absent at scaffold) | n/a to figures/Lean |

Literal evidence (`06`, 19:18, current tree):

```
12:    "figures": "pnpm run generate:figures",
13:    "generate:figures": "uv run python scripts/figures/main.py",
16:    "verify": "pnpm run type-check",
30:    "build:full": "pnpm run generate:figures && pnpm run build",
    verify:lean: (ABSENT)      verify:py: (ABSENT)
```

`parity.ts` only requires six keys — `build, verify, figures, selfcitations, selfcitations:check, validate` (`scripts/tasks/parity.ts:28`) — and checks only that they exist and are non-empty (`:43-47`). It never inspects the `figures` body or the `verify` composition. **Measured: `parity ✓ SPEC-004 contract holds: script keys present, exactly one version marker pair…` (exit 0).**

### 2.2 `scripts/build.ts`

- `06` (read in full, 81 lines): calls `cleanupOldVersions → syncCitationMetadata → syncSelfCitations → syncCounts → injectDevVersion → compilePDF → generateChecksums`. **No reference to `figures`, `images/`, `lean/` or `lake`** (`grep -in 'figures|images|lean' scripts/build.ts` → only the `cleanupOldVersions`/`SPEC-004 §2` false positives).
- Same result in all five siblings (`grep -in lean scripts/build.ts` → only `cleanup…` lines in 01–05).
- **Verdict in 06: pass / unaffected** — the figure step lives in `build:full`, not in `build.ts`, so an empty registry cannot break the build.
- Note (§5): `06`'s `build.ts` was byte-divergent from the siblings at 19:04 (older `getCommitEpoch` epoch scheme) and was ported to the content epoch by commit `c686ee3` at 19:17 — *not* a figure/Lean matter.

### 2.3 `.release-it.ts` hooks

| repo | `before:init` | `after:bump` |
|---|---|---|
| 01–05 | version guard, `csl:check` | `preprint-notes`, `csl:check`, **`generate:figures`**, `tsx scripts/build.ts ${version}` |
| **06 (scaffold)** | version guard, `csl:check` | **`generate:figures`**, `tsx scripts/build.ts ${version}` |
| **06 (after 19:14 wave)** | version guard, `csl:check` | `preprint-notes`, `csl:check`, **`generate:figures`**, `tsx scripts/build.ts ${version}` |

- The release hook **keeps `pnpm run generate:figures` in `06`** → with the empty registry it is a **no-op, exit 0** (same entry point measured in §2.5). It cannot fail the release for lack of figures.
- The hook was *not executed* here (release path commits, tags and pushes); verdict is by inspection plus the measured exit 0 of the exact command it runs.
- The scaffold's removal of `preprint-notes` from `after:bump` was a *pinned-file* divergence (§5) — restored by the concurrent wave at 19:14.

### 2.4 `scripts/tasks/counts.ts` — image and Lean counters and marked regions

| repo | counters present | `images.files` guard | marked regions (`REGIONS`) |
|---|---|---|---|
| 01 | `lean.theorems`, `lean.axioms`, `lean.sorry`, `images.files` | … | 1 (`docs/architecture.md` `images-files`) |
| 02 | `pytest.*`, `lean.*`, `images.files` | … | 3 (`tests/README.md`) |
| 03 | `pytest.*`, `lean.*`, `tex.lean_tags`, `images.files` | … | 10+ |
| 04 | `lean.lines/theorems/axioms/sorry`, `images.files` | … | 2 (`README.md`) |
| 05 | `pytest.*`, `testref.*`, `lean.*`, `kkgt.sections`, `images.files` | … | 13 (README, tests/README, main.tex) |
| **06** | **`testref.occurrences`, `testref.distinct`, `images.files` only — no Lean counters** | `countFiles()` returns 0 when `images/` is absent | **`const REGIONS: Region[] = [];` (line 120)** |

Literal evidence (`06`):

```
63| function countFiles(dir: string): number {
64|   if (!existsSync(dir)) return 0;                    ← images/ absent → 0, never throws
65|   return readdirSync(dir).filter(...).length;
92|     id: 'images.files',
94|     measure: () => countFiles('images'),
120| const REGIONS: Region[] = [];
114| /* No marked region yet: this manuscript states none of its numbers as a
117|  * region table is per-repository by design (SPEC-004 §3.1), so it grows with
118|  * the verification wave and not from a donor's manuscript. */
```

- **Verdict: pass, by design.** Measured: `counts:check ✓ 0 marked region(s) and docs/counts.md match the measured values (testref.occurrences=0, testref.distinct=0, images.files=0).` exit 0.
- The missing Lean counters are *not* a hole: `scripts/tasks/counts.ts` is in `shared-files.json`'s **`excluded`** table — `"per-repository counter table by design: its counters, Lean file list and marked regions are that repository's own (SPEC-004 §3.1)"`. The counter table is the sanctioned per-repository seam.
- Cosmetic only: the file header (line 7) still says "the Lean source statistics and the figure inventory"; `counts.ts` is excluded from pins, so this is a local prose fix, no port.

### 2.5 `scripts/figures/*`

| repo | `main.py` | `generators/` | registry |
|---|---|---|---|
| 01 | 3 025 B | 30 generator modules + `__init__.py` | populated |
| **02** | 2 994 B | **`__init__.py` only** | **empty** |
| 03 | 3 148 B | empty dir + `CW3_all_figures.py`, `CW3_gue_figures.py` drivers | via drivers |
| 04 | `build.sh` + `cd_correspondance.tex` (Docker pdfTeX) | n/a | n/a |
| 05 | 4 678 B | `__init__.py`, `registry.py`, `rc.py`, `v202.py` | populated |
| **06** | 2 994 B | **`__init__.py` only** | **empty** |

- `06`'s `main.py` and `generators/__init__.py` are **byte-identical to `02`'s** (`diff … && echo IDENTICAL` → `IDENTICAL`).
- Empty registry: `_generators: Dict[str, Callable] = {}` (line 9); `generate_all()` iterates `sorted(_generators.keys())` → zero iterations → **exit 0**.
- Measured (output redirected to scratch so the repository is untouched):
  ```
  $ python3 scripts/figures/main.py --output-dir <scratch>   →  EXIT=0   (no output)
  $ python3 scripts/figures/main.py --list                   →  Available figures:   EXIT=0
  ```
- **Side effect (worth knowing):** `main.py:84` runs `output_dir.mkdir(parents=True, exist_ok=True)` *before* the `--list` branch, so even `pnpm run figures --list` creates an empty `images/` directory in a repository that deliberately has none. Observed live: my `--list` probe created `06/images/`; I removed it with `rmdir` and re-verified `git status --porcelain` clean (empty directories are git-invisible, so no gate would have noticed either way). `02` cannot hit this — it already tracks an empty `images/`.
- `scripts/figures/README.md` in `06` documents a `pyproject.toml` and a pipeline that do not exist yet — cosmetic, not pinned, not gated.

### 2.6 `docs/architecture.md` rows

| repo | row 7 (Figures) | row 8 (Counts) |
|---|---|---|
| 01 | generators of `scripts/figures/generators/` → `images/` …56 files (measured region) | "the Lean sources with comments stripped, the `images/` inventory" |
| **02** | **"— (this repository commits no figure: no `images/` directory is tracked) … the `pnpm run figures` alias refuses to run while `images/` carries tracked files; nothing: no figure is tracked, so no artifact can go stale"** | Lean sources + `images/` inventory |
| 03 | `CW3_all_figures.py` … eight PDFs | Lean sources, `\Lean{…}` tags, `images/` |
| 04 | `scripts/figures/*.tex` … one PDF | Lean sources + `images/` |
| 05 | generators of `scripts/figures/` … five/six PDFs pinned by `FIGURE_MD5` | Lean sources, census, `TestSection<N>`, `images/` |
| **06** | **"the generators registered in `scripts/figures/` — none yet: the manuscript carries no external figure"** | **"the measurements of the working tree (no editable origin) … the counter table of this repository by design (SPEC-004 §3.1)"** — Lean sources *removed* from the text |

- **Verdict: pass (prose only, no gate).** `06`'s row 7 is the inline-TikZ case stated as a first-class row; row 8 drops the Lean clause that `01–05` carry.
- Row 7's detail link points at the family document instead of a local one: line 76 ``[`figures.md`](https://github.com/omega-pcf/05-kkgt/blob/main/docs/figures.md)`` — the same external-pointer pattern `docs/style-guide.md:54` already uses.

### 2.7 `docs/README.md`

- `01/03/04/05`: enumerate `figures.md` in the tree and in **Contents** ("What `pnpm run generate:figures` guarantees and why…").
- `02`: has `docs/figures.md` on disk but does **not** enumerate it (`grep -n figures.md 02/docs/README.md` → empty).
- **`06` (lines 23–26):** *"Three documents join this tree with the work that produces them: `counts.md` …, `witness-inventory.md` … and **`figures.md` (the figure pipeline, written with the first figure). They are not enumerated above before they exist."*
- **Verdict: pass** — the absence is declared in the index itself; no gate reads `docs/README.md`.

### 2.8 `docs/figures.md`

- Present in **01, 02, 03, 04, 05**; **absent in 06** (`ls: cannot access …/docs/figures.md`).
- `02`'s version is the 12-line no-figure declaration (full text):

  > *"# Figures — This manuscript generates no figures. No `images/` directory is tracked, and `pnpm run figures` answers that there is nothing to regenerate; the `pnpm run generate:figures` entry point (`scripts/figures/main.py`) is there for auditing only. … With no figure there is no caption, generator or determinism contract to document in this repository; those rules belong to the siblings that do ship figures."*
- **No script or gate references `docs/figures.md`**: `grep -rn figures.md scripts/ --include='*.ts'` → empty in all six repos; no `.github/workflows` exists in any of the six repos.
- **Verdict in 06: absent, not gated.** The decision is recorded twice: `SCF-001` §4.4 *"`docs/figures.md` joins the tree with the first figure"* and `PEND-001` row `FIG-001` (open — the author's decision).

### 2.9 `README.md` sections

| repo | Figures section | Lean section | `verify:lean` in commands |
|---|---|---|---|
| 01 | note at :111 | `lean/` bullets :72-73 | :90 |
| 02 | note at :70 (no figure section) | no Lean section (has `lean/` though) | — |
| 03 | note at :95 | Lean bullet with counted declarations :67 | :81 |
| 04 | `### Figures (scripts/figures/)` :67 | Lean build notes :84 | :81 |
| 05 | `### Figures (images/)` :63-65 | `### Formal Verification (lean/)` :53-57 | :71 |
| **06** | **no section; one line at :50** — *"**`scripts/figures/`**: the figure entry point. **No generator is registered yet: the manuscript carries no external figure**, and the round's own analysis figures stay under `rounds/v1/datos/figuras/`."* | **no section**; :57 `pnpm run verify  # = type-check` | — |

- **Verdict: pass.** `selfcitations:check` only validates the `badge`/`citation` regions; nothing requires a Figures or Lean section.

### 2.10 The full gate run (`06`, read-only, `git status` clean before and after)

Run twice — at 19:05 (scaffold-state tree) and 19:18 (post-wave tree, HEAD `c686ee3`) — **both exit 0**:

```
$ pnpm run validate
selfcitations:check ✓ README.md regions match the rendered output and main.tex carries the clean vX.Y.Z token…
parity ✓ SPEC-004 contract holds: script keys present, exactly one version marker pair…
counts:check ✓ 0 marked region(s) and docs/counts.md match the measured values
             (testref.occurrences=0, testref.distinct=0, images.files=0).
inventory:check ✓ docs/witness-inventory.md matches the measured census.
manifest ✓ 27 shared files match scripts/shared-files.json (sha256); 10 documented exclusions.   [26 at 19:05]
[csl] citation.csl.json: 199 items — 0 error(s), 0 warning(s) ✓
verify → type-check → tsc --noEmit
VALIDATE_EXIT=0
$ git -C 06-law-instrument status --porcelain   →  (empty)
```

**Nothing in `06` fails, and nothing figure/Lean-related no-ops silently *into a failure*.** The only non-green observation in the whole audit is the side effect in §2.5 (empty `images/` created by the entry point) and the pin divergence in §5.

### 2.11 Sites that would fail *if invoked directly* (none are)

- `pnpm run verify:lean` in `06` → pnpm "Missing script" error. **No gate invokes it**: `validate → verify → type-check`; `build:full` → `generate:figures → build`; `.release-it.ts` → `preprint-notes, csl:check, generate:figures, build.ts`. SPEC-004 §3 declares the key only "when it has a `lean/`", and `04` is the in-family precedent for a reduced `verify` (`verify:lean && type-check`, no `verify:py`).
- `pnpm run generate:figures --figure anything` → `KeyError: Generator 'anything' not found` (exit 1) — the registry is empty. Not reachable from any gate; reachable only by hand, and only by naming a figure.

---

## 3. Question 1 — is `06-law-instrument`'s current shape standard or divergent?

### 3.1 Against SPEC-004's declared composition → **standard**

| SPEC-004 declaration | `06`'s shape | verdict |
|---|---|---|
| §3 `verify` = "`verify:py` (when the repo has Python tests), `verify:lean` (when it has a `lean/`), `type-check`" | `verify = type-check` (no `tests/`, no `lean/`) | **standard** — identical rule to `04`, which drops `verify:py` |
| §3 `figures` = "regenerate the repo's figures **through its own mechanism**, byte-stable" | alias → empty registry (mechanism of `02`, alias of `01/03/05`) | **standard** — §3.1: "behind the alias the mechanism stays local" |
| §3.1 "`02` … a declaration that the repository commits no figures (`images/` empty) which exits 0" | `06` exits 0 by empty registry instead of by shell guard | **behaviourally equivalent, textually undeclared** — the only genuine documentation gap found |
| §3.1 counts: "`scripts/tasks/counts.ts` … its counters, Lean file list and marked regions are that repository's own" (in `shared-files.json` → `excluded`) | Lean counters omitted, `REGIONS = []` | **standard by construction** |
| parity contract: six script keys, version marker, `validate` runs `selfcitations:check` | all hold (`parity ✓`) | **standard** (measured) |
| AC-14: `git diff --exit-code -- images/` clean after `pnpm run figures` | vacuously clean (no tracked file) | **pass vacuously**; note AC-14 is **unwired in all six repos** (`grep -rn 'diff --exit-code' scripts/` → none; no CI workflows anywhere) |
| `docs/figures.md`, README Figures/Lean sections | not in any contract | not required |

**All gates green: `pnpm run validate` exit 0, twice, on a clean tree.**

### 3.2 Against what the siblings actually carry → **divergent in four documented ways, none gated**

Measured inventory (`git ls-files images/ | wc -l`, `git ls-files lean/ | wc -l`):

| repo | tracked `images/` files | tracked `lean/` files | `docs/figures.md` | `verify:lean` |
|---|---|---|---|---|
| 01 | 56 | 7 | yes | yes |
| 02 | **0** | 5 | yes | yes |
| 03 | 8 | 10 | yes | yes |
| 04 | 1 | 4 | yes | yes |
| 05 | 6 | 4 | yes | yes |
| **06** | **0 (no directory)** | **0 (no directory)** | **no** | **no** |

- 5/5 siblings have a Lean project and a `verify:lean` key; **06 has neither** → divergence (declared: `SCF-001` §4.5, `PEND-001` `LEAN-001` "not applicable today").
- 4/5 siblings have a populated `images/` + a real generator; `02` has the empty registry **plus a loud guard**; `06` has the empty registry **plus the silent alias** → `06`'s `figures` body differs from **all five** siblings, and is the *only* repo where the no-figure form is silent.
- 5/5 siblings carry `docs/figures.md`; `06` defers it (documented twice).
- 5/5 siblings' `counts.ts` carries `lean.*` counters; `06` carries none (sanctioned: `excluded` table).
- 5/5 siblings' READMEs carry a Figures and/or Lean section; `06` documents both absences inline instead.

**Net:** standard against the *contract*, divergent against the *inventory* — and every divergence is declared in `06`'s own reports. The divergence is in *documentation completeness*, not in build behaviour.

---

## 4. Question 2 — what exactly would have to be parametrised so an inline-TikZ-only manuscript is first-class?

"First-class" = the case is (a) declared in the contract, (b) exercised by a gate rather than tolerated by silence, (c) achievable without touching a manifest-pinned file.

| # | Candidate change | File(s) | Manifest-pinned? | Repositories touched | Gates affected |
|---|---|---|---|---|---|
| **P1** | Declare the empty-registry/inline-TikZ form in SPEC-004 §3.1 alongside `02`'s guard (one bullet) | `05/docs/specs/20261120_SPEC-004_…md` | **No** (specs are per-repo snapshots, not in `files`) | 1 (05) | none |
| **P2** | Give `06` a *loud* figure gate (adopt `02`'s one-line shell guard: fail if `images/` ever gains tracked files while no generator is registered) | `06/package.json` (`figures` key) | **No** — `package.json` is in `shared-files.json` → `excluded`: *"per-repository identity root … asserted by parity.ts instead"* | 1 (06) | `parity` still passes (key exists, non-empty); `validate` still exit 0 |
| **P3** | Add the 12-line no-figure `docs/figures.md` now (as `02` has) instead of at the first figure | `06/docs/figures.md` (new) + `06/docs/README.md` line + `06/docs/reports/README.md` index row | **No** (docs not pinned) | 1 (06) | none — no script reads `docs/figures.md` (measured) |
| **P4** | Fix cosmetic prose: `counts.ts` header still says "Lean source statistics"; `scripts/figures/README.md` documents a nonexistent `pyproject.toml` | `06/scripts/tasks/counts.ts`, `06/scripts/figures/README.md` | **No** — `counts.ts` is `excluded` *"by design"*; `scripts/figures/*` is not in `files` | 1 (06) | `counts:check` re-run (exit 0) |
| **P5** | Make `parity` *assert* the no-figure shape (e.g. "a repo with no tracked `images/` must carry `02`'s guard or an empty registry") | `scripts/tasks/parity.ts` | **YES — pinned** (`files` entry, sha `1fbbf966…`) | **6** (01–06) + 6 × `pnpm run manifest` + 6 × `pnpm run validate` = **18 operations** | `parity` in all six (behaviour change only in the no-figure case, i.e. only `02`/`06` ever exercise it) |
| **P6** | Make `.release-it.ts`'s `after:bump` figure step conditional on a registry existing | `.release-it.ts` | **YES — pinned** | **6** + 6 manifest refreshes + 6 gate runs | none today — the step already no-ops at exit 0 in `02` and `06` |
| **P7** | Wire AC-14 (`git diff --exit-code -- images/`) into `validate` | new task script, or `counts.ts`/`parity.ts` | if placed in `counts.ts`/`parity.ts` → **YES pinned**; as a new unpinned task → **No** (but then `package.json` `validate` changes — unpinned) | 6 if pinned; 1 if added to `06` alone | adds a gate to `validate`; today it is a manual criterion in all six |
| **P8** | Lean side: add `lean.*` counters / `verify:lean` / Lean README section | `06/scripts/tasks/counts.ts` (excluded), `06/package.json` (excluded), `06/README.md` (unpinned) | **No** | 1 (06), only if/when `lean/` exists | `counts:check`, `verify` — both already designed to grow this way (`04`/`02` precedents) |

**Everything that makes the inline-TikZ case first-class (P1–P4, P8) touches only files that the family already declares per-repository: 0 pinned files, 0 mandatory sibling ports.** The only changes that would need a six-repository port are P5–P7 — and all three are *strengthening* gates, not enabling them: none of them unblocks anything that is currently red.

---

## 5. Manifest pins — the byte-identity picture (measured, two snapshots)

`scripts/shared-files.json` pins 26–28 files per repo; `manifest.ts --check` verifies **local file vs local pin only** — there is no cross-repository comparator, and no CI exists in any of the six repos. Consequence: every repo stays green while family byte-identity breaks.

**Snapshot A — 19:04 (before the concurrent wave), 6 of 26 pinned files divergent:**

| pinned file | 01 | 02 | 03 | 04 | 05 | 06 | cause |
|---|---|---|---|---|---|---|---|
| `.release-it.ts` | 38b02ca6 | 38b02ca6 | 38b02ca6 | 38b02ca6 | 38b02ca6 | **ffa52dcb** | `06` had no `preprint-notes` task → hook lines dropped |
| `scripts/build.ts` | af85b19b | af85b19b | af85b19b | af85b19b | af85b19b | **cb9c3b66** | `06` scaffolded (09:57) *before* the content-epoch port `fdf7c7e` (18:52) |
| `scripts/tasks/compile.ts` | 77fe34f0 | … | … | … | 77fe34f0 | **7cb24097** | same |
| `scripts/utils/git.ts` | 9c191b90 | … | … | … | 9c191b90 | **1595222a** | same |
| `docs/witness-contract.md` | **768af101** | 768af101 | 768af101 | 768af101 | 72606a23 | 72606a23 | `01`–`04` behind the `05`/`06` witness wave |
| `docs/witness-decisions.md` | **bc839267** | bc839267 | bc839267 | bc839267 | d095043d | d095043d | same |

Manifest files themselves: **three distinct copies** (`01–04` = `7fda8e08…`, `05` = `51a3db25…`, `06` = `4bd0157a…`), and `06`'s `description` still said *"change it in all **five** repositories (01…05)"* — a stale cardinality. Yet `manifest:check` exited **0 in all six repos** (measured individually).

**Snapshot B — 19:17 (mid-wave, all six repos being ported concurrently): 3 of 28 divergent** — `selfcitations.ts` and `scripts/utils/git.ts` (`01–05` = `1a58e58b`/`9d87cda4`, `06` = `e947f096`/`9c191b90`), plus the new pin `scripts/tests/dev-identifier.test.ts` present in `01–05`, **missing in `06`**. Manifests had converged to `ddf0ac3a` (`01–04`) / `9359a168` (`05`) / `19f6f419` (`06`). By 19:17:35 `06` had already committed `4872971 chore(shared): sync the witness docs and repin the family manifest` and `c686ee3 chore(build): rebuild the pdf on the content epoch`, and `06`'s `validate` was green again (27 pins).

**Reading:** none of this divergence was caused by the missing figure or the missing Lean project — it was a *port-timing* artefact (the wave reached `06` last) plus one *shape-driven* edit (the `preprint-notes` hook removal, which is a script-key difference, not a figure/Lean difference). The live wave is also the best available measurement of what a pinned-file port actually costs: **1 file copy + 1 `pnpm run manifest` + 1 `pnpm run validate` per repository = 18 operations for six repositories, with the family transiently divergent (5 of 6 dirty trees) until the last repo lands.**

---

## 6. Question 3 — recommendation, with the build-divergence cost of each option

### Option 1 — **change now** (parametrisation as a declared, gated case)

- *Minimal (P1–P4):* **3 files** (`05` SPEC-004 bullet, `06/package.json` guard, `06/docs/figures.md` + 2 index lines), **3 repositories**, **0 pinned files**, **0 sibling ports**, **0 gate-state changes** (`parity`, `validate`, `manifest:check`, `counts:check` all still exit 0 — verified that parity only checks key existence).
- *Full (add P5/P6):* **+2 pinned files** (`parity.ts`, `.release-it.ts`) → **6 repositories × (edit + manifest refresh + validate) = 18 operations**, transient divergence in up to 6 repos, and `parity`'s behaviour changes in **all six** repos for a case that only `02`/`06` can even reach.
- *Gain today:* a loud failure instead of silence in `06` (P2), and a declared contract line (P1). *No gate turns from red to green — none is red.*

### Option 2 — **change later with the first real figure**

- **0 files now.** At figure time: `06`-local set of ~6 files — `scripts/figures/generators/*` (register), `docs/figures.md` (new), `docs/README.md` (already anticipates it), `docs/architecture.md` row 7 (1 line), `README.md` (Figures section), `scripts/tasks/counts.ts` (add a region only if the prose quotes a number).
- **0 pinned files → 0 sibling ports → 0 gate-state changes.** Local re-runs only: `counts:check` (1 repo).
- Crucially: if the first figure stays **TikZ-inline** (`\includegraphics` = 0, as today), **nothing in that set is even required** — the current shape already covers it, as measured.
- Precedent in family: `02` already went exactly this route (empty registry now, guard + `docs/figures.md` declaring the state), and `PEND-001` already schedules `docs/figures.md` "with the first figure".

### Option 3 — **no change**

- **0 files, 0 repos, 0 gates, 0 divergence.**
- Residual risk, stated plainly: (i) SPEC-004 §3.1 declares only `02`'s guard form, so `06`'s silent-alias form is *tolerated but not written down*; (ii) `06`'s `figures` gate cannot detect a hand-committed figure — but neither can the siblings', because AC-14 is unwired in all six repos (measured: no `git diff --exit-code` in any `scripts/`, no CI in any repo). The genericness loss is therefore **documentation-level, not behaviour-level**.

### Recommendation

**Change later with the first real figure; no change on the Lean side; propagate nothing to the siblings now.**

Rationale in numbers: the figure/Lean seams are all in `excluded`/unpinned files, so a future change costs **~6 files in 1 repo, 0 pinned files, 0 ports, 0 gate changes**; doing it *now* buys **0 red-to-green transitions** (all gates measured exit 0); propagating any *pinned* variant to the siblings costs **18 operations across 6 repositories** and would add a third concurrent port to a family that already showed **2 open byte-identity clusters at 19:04** and was mid-port on **3 pins at 19:17**. The one thing worth doing *immediately* costs nothing and is not a port: nothing — the state is already recorded in `SCF-001` §4.4–4.5 and `PEND-001` (`FIG-001`, `LEAN-001`), which is where the operator's decision will land when the first figure arrives.

**Files that would have to change, per option:**

- *Later, at the first figure (recommended):* `06-law-instrument/scripts/figures/generators/*`, `06-law-instrument/docs/figures.md` (new), `06-law-instrument/docs/architecture.md`, `06-law-instrument/README.md`, `06-law-instrument/scripts/tasks/counts.ts` (only if a counted claim is added), `06-law-instrument/docs/README.md` — **all non-pinned**.
- *Now, if the operator wants the loud gate anyway:* `06-law-instrument/package.json`, `06-law-instrument/docs/figures.md`, `05-kk-golden-throat/docs/specs/20261120_SPEC-004_…md` — **all non-pinned**.
- *Only if the contract itself is formalised (not recommended now):* `scripts/tasks/parity.ts` and/or `.release-it.ts` — **both pinned → 6 repositories + 6 `pnpm run manifest` refreshes + 6 `pnpm run validate` runs**.
- *Lean side:* nothing, until `lean/` exists (`verify:lean`, `lean.*` counters, README section are all in non-pinned files and follow the `02`/`04` precedents).

---

## 7. Appendix — raw evidence index

| claim | command | result |
|---|---|---|
| 06 full gate chain green | `pnpm run validate` in `06` (19:05 and 19:18) | `VALIDATE_EXIT=0`; `git status --porcelain` empty before and after |
| parity contract | `pnpm exec tsx scripts/tasks/parity.ts` | `parity ✓ SPEC-004 contract holds: script keys present…` exit 0 |
| counts with absent `images/`, no Lean | `pnpm run counts:check` | `counts:check ✓ 0 marked region(s) … (testref.occurrences=0, testref.distinct=0, images.files=0)` |
| manifest locally green | `pnpm run manifest:check` in **all six** | `manifest ✓ 26/27 shared files match scripts/shared-files.json (sha256); 10 documented exclusions.` exit 0 in every repo |
| empty registry exits 0 | `python3 scripts/figures/main.py --output-dir <scratch>` / `--list` | `EXIT=0` / `Available figures:` `EXIT=0` |
| entry point creates `images/` | `grep -n mkdir scripts/figures/main.py` | `84: output_dir.mkdir(parents=True, exist_ok=True)` (before the `--list` branch) |
| 06 figure keys | `grep package.json` | `figures: pnpm run generate:figures`; `verify:lean: (ABSENT)`; `verify: pnpm run type-check` |
| inventory | `git ls-files images/ \| wc -l`, `git ls-files lean/ \| wc -l` | 56/7, **0**/5, 8/10, 1/4, 6/4, **0/0** |
| `\includegraphics` / TikZ | `grep -c` on `06/main.tex` | `0` / `2` |
| no gate reads `docs/figures.md` | `grep -rn figures.md scripts/ --include='*.ts'` (×6) | empty; no `.github/workflows` in any repo |
| no AC-14 wiring | `grep -rn 'diff --exit-code' scripts/` (×6) | empty |
| pinned divergence snapshot A (19:04) | sha256 over all `files` entries ×6 | 6/26 divergent (table §5) |
| pinned divergence snapshot B (19:17) | same | 3/28 divergent; `06` clean at `c686ee3` |
| 02's guard | `pnpm run figures` in `02` | `figures: no committed figures in this repository (images/ empty); nothing to regenerate` exit 0 |
| `06` figure/Lean decisions on record | `SCF-001` §4.4–4.5, `PEND-001` rows | "`generate:figures` exits 0 with nothing to write. `docs/figures.md` joins the tree with the first figure." / "`LEAN-001` … not applicable today" |
