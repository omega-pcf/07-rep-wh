# Tests for the manuscript (package `instrument`)

The verification suite of this repository, ported from the delivered round
by the plan in
[`docs/reports/20261202_TST-001_reconnaissance_and_port_plan.md`](../docs/reports/20261202_TST-001_reconnaissance_and_port_plan.md)
(§3 is the layout of this directory). The suite reads the round's shipped
JSON **in place** under `tests/fixtures/` and anchors every claim on `main.tex`;
it never executes a round script and never consults OpenAlex.

What exists today is the harness batch: the shared foundation below plus
the contract test. The claim modules of batch 1 are listed with what each
will back. The TypeScript harness (`pnpm run test:build`) carries the
non-manuscript property tests, including `scripts/tests/preprint-notes.test.ts`:
it runs the release hook against synthetic fixtures (the concept DOI decides,
the key list is the fallback only without one, a second pass is byte-identical),
so the guard is covered without depending on this repository's own entry.

## Layout

```
tests/
├── README.md                     # this file: what each module backs, the anchor
│                                 #   convention, how to run the suite
├── conftest.py                   # collection hook: stashes the collected items for
│                                 #   the `section` contract test (pattern: 05-granularity)
├── src/instrument/
│   ├── __init__.py               # re-exports of the shared constants
│   ├── constants.py              # neutral shared numbers: Z=1.96, TOL_ROUND=5,
│   │                             #   BASE_ALL=55094, BASE_JOURNAL=26546, N_SECTIONS=46,
│   │                             #   SAMPLE_MIN/MID/MAX=20/50/77, SEED=7
│   ├── cells.py                  # the table-cell / row helpers the claim tests
│   │                             #   parse the same way: number(cell),
│   │                             #   estimate_cell(cell, table),
│   │                             #   interval_cell(cell, table),
│   │                             #   row_in(rows, pattern[, scope])
│   └── harness.py                # REPO_ROOT, MAIN_TEX, read_manuscript(),
│                                 #   table_rows(label) / row(label, key), load_fixture()
│                                 #   (+ FIXTURES), wilson(p,n),
│                                 #   krippendorff_alpha(pairs), stratified_estimate(...)
├── test_contract.py              # marker `section`: no import of rounds/ or a script
│                                 #   (sys.modules + AST), figure writers live in
│                                 #   scripts/figures/, the fixtures resolve, every
│                                 #   \testref{...} of main.tex names a collected test
│   # ── batch 1: one module per manuscript statement (TST-001 §3) ──
├── test_corpus_consultas.py      # ← PORT reproducir_consultas: the URL/filter/seed
│                                 #   grammar of §3.6 against the shipped registries
├── test_dimension_estimates.py   # ← reproducir_estimaciones §Línea 1 (table
│                                 #   tab:dimensiones: 8 estimates + 8 Wilson intervals
│                                 #   + per-thousand + the strata-footnote totals)
├── test_periodos_estatus.py      # ← reproducir_estimaciones §periodos + §estatus
│                                 #   (tab:periodos, the 44/30/28/18/17 % status row)
├── test_cruces_l1.py             # ← reproducir_estimaciones §S∧U∧R + §S∧T
├── test_acuerdos.py              # ← reproducir_estimaciones §acuerdo L1+L2 and the
│                                 #   PORT of fiabilidad.py: the seven α of §3.5/§4
├── test_relaciones.py            # ← reproducir_estimaciones §T4 + §PC4/PC7/PC8
│                                 #   (tab:relaciones, 10 estimates, census 17, 4 of 803)
├── test_territorio.py            # ← reproducir_estimaciones §T5: all 46 rows of
│                                 #   tab:territorio and "43 have relevant works"
├── test_saturacion.py            # ← PORT saturacion.py: the <5 % stopping rule of §3.4
│                                 #   and the caption claim "All dimensions saturate."
└── test_consultas_l2.py          # ← PORT generar_registro_l2.py: the registry totals
                                  #   of tab:consultas and the BH arithmetic (A.2)
```

## What each module will back

Landed and green: `test_corpus_consultas`, `test_dimension_estimates`,
`test_acuerdos`, `test_relaciones`, `test_territorio`,
`test_consultas_l2`, `test_periodos_estatus`, `test_cruces_l1` and
`test_saturacion` — 204 tests together with the contract suite. **One
claim has one owner**: where two modules asserted the same figure, the
owner kept it and the copy was deleted — the Line-2 `$S$` row and the
black-hole stratum with `test_consultas_l2`, the CQ2 share sentence and
the `S\wedge U\wedge R` counts with `test_corpus_consultas` — and the
readers two modules had duplicated now live in `instrument.registry`
(the sample registry's totals, samples and strata) and
`instrument.cells.row_cells`. The saturation module asserts the caption
against `datos/ronda3_resultados.json`, the authoritative end state; the
round-2 snapshot `datos/saturacion_r2.json` is asserted only as
superseded (finding F2).

Each claim test owns the computation that produces its numbers and asserts
them; no module under `tests/` imports a script of the round or anything
in the delivered round, so the port copies the *algorithms* (Wilson, Krippendorff
alpha, the stratified estimate) into `instrument.harness` once and each
test calls them on the fixture it reads.

| module | backs (manuscript) | fixtures (under `tests/fixtures/`) |
|---|---|---|
| `test_corpus_consultas` | §3.6: the `title_and_abstract.search` / journal / `publication_year` / `group_by` / `sample` `seed=7` grammar of the query sentence | `consultas_openalex.json`, `consultas_openalex_2026-10-29.json` |
| `test_dimension_estimates` | §4.1 and table `tab:dimensiones` (the headline table: estimates, intervals, per thousand, the 1,754/1,865/497 strata footnote, the two zeros) | `datos/linea1_ciego/{codificacion_ciega, rondaC_resultados_ciego}.json`, `datos/ronda2_resultados.json` |
| `test_periodos_estatus` | table `tab:periodos` (7 × 3 periods + change ratios) and the CQ2 status percentages, "26,546 of the 55,094 … 48 %" | `datos/linea1_ciego/{series_periodos_metodo, final_series_lugares_ciego}.json` |
| `test_cruces_l1` | §4.1: the sample of 20 of `S∧U∧R` (2/3/10/5 → about 4), `38 of the 1,284`, the toy rows "178 (144–204)" and "5 (1–26)" | `datos/linea1_ciego/pc1_ciego.json`, `…/toy/toy_codif_c{1,2}.json`, `…/toy/registro_toy_2026-11-03.json` |
| `test_acuerdos` | §3.5/§4: α = 0.90 (n=170), 0.65 (n=21), 0.76, 0.75 (n=417), 0.69, 0.58, 0.61 (n=500), 1.00/0.15 (n=18/9), toy 9/10 and 8/13 | `datos/linea1_ciego/{l1_fiabilidad_agente4, lista_recodificacion_l1}.json`, `datos/linea2/registro/{fiabilidad_agente5, codificacion_l2_muestras_2026-10-30, recod_S_A, recod_S_B, lista_recodificacion_S, fiabilidad_2026-11-01_codificador2}.json` |
| `test_relaciones` | table `tab:relaciones`: the 10 estimates with intervals, the census row 17, the four zeros, Hilbert–Pólya 38, "Proved separations 46 (8–215)", "4 of 803" | `datos/linea2/registro/{lista_muestras, codificacion_l2_muestras_2026-10-30, codif_sec20_2026-11-01, codif_lote_6, codif_metodos_teorias_2026-11-01}.json` |
| `test_territorio` | table `tab:territorio`: all 46 rows (S-journal, BH-journal, estimate, CI) and "of the 46 MSC2020 sections searched, 43 have relevant works" | `datos/linea2/registro/{lista_muestras, codificacion_l2_muestras_2026-10-30, codif_sec20_2026-11-01}.json` |
| `test_saturacion` | §3.4 "Expansion stopped when a round contributed fewer than 5 % … or after four rounds" and the caption "All dimensions stopped expanding: six by the 5% rule within three rounds, the methodological one only at the fourth." | `datos/{codificacion, ronda3_resultados, saturacion_r2}.json` |
| `test_consultas_l2` | appendix A.2 `tab:consultas` rows and the BH arithmetic (164,634−11,860, 96,161−5,792) | `datos/linea2/registro/{definicion_consultas_l2, _res_S_raw, _res_BH_raw, consultas_openalex_l2_2026-10-30}.json`, `datos/ronda1_resultados.json`, `datos/pc1_final.json` |

`tests/test_contract.py` backs the suite itself (its four rules are in the
module docstring), and `instrument.harness.FIXTURES` declares every fixture
above so the contract test can prove they resolve.

Two honest gaps travel with batch 1 (TST-001 §4/§5): `test_saturacion` is
**red on day one** — the shipped fixture contradicts the caption (finding
F1) and only the author can resolve it — and the four round figures
(`f1`–`f4`) have no `main.tex` anchor yet (FIG-001), so no test parses one.

## The anchor convention

Every claim test parses the sentence or table cell it backs **out of
`main.tex`** with a regex, recomputes the same value from the shipped
fixture, and asserts that the parsed value equals the computed one — so a
rephrased sentence forces the anchor update in the same commit. Examples
of the anchors (TST-001 §3): `No work in the full corpus \(55,094\)`,
`base corpus \(26,546\)`, `α=0.90`, `about 880 relevant journal articles`,
`19 of 26 works`, `of the 46 MSC2020 sections searched, 43 have relevant
works`, `All dimensions saturate.`, and the table rows through
`instrument.harness.table_rows("tab:…")` / `row("tab:…", key)`, whose
cells stay raw TeX for the test's own regex.

The comparison inherits the manuscript's precision: `TOL_ROUND = 5` for a
figure the manuscript prints rounded (the round's own `comprobar(…, tol=5)`),
exact integers where the manuscript prints integers, `Z = 1.96` for every
Wilson interval.

## Rules of the suite

* **No import of a script or of `rounds/`** — enforced by
  `tests/test_contract.py` over `sys.modules` and over the AST of every
  `.py` under `tests/`. The four FIGURE writers belong to
  `scripts/figures/`; no test may import them or any other script.
* **No helper asserts or prints.** `instrument.constants`,
  `instrument.harness` and `instrument.cells` hold values and pure
  functions only (a malformed cell raises `ValueError`, never an
  `assert`); assertions live in the tests, and the suite's contract is
  values, not stdout.
* **Fixtures are the round's committed data**, read in place under
  `tests/fixtures/` through `instrument.harness.load_fixture`; `tests/`
  carries nothing the round does not ship (TST-001 §3), and a script
  that hits the OpenAlex API is tested against the JSON the round
  already ships — `reproducir_consultas.py` never runs.

## Running the suite

```bash
uv run pytest tests/ -q                 # the whole suite
uv run pytest tests/ -q -m 'not slow'   # the not-slow gate (what verify:py runs)
uv run pytest tests/ -q -m section      # the contract test alone
```

`pyproject.toml` already declares `testpaths = ["tests"]`,
`pythonpath = ["tests/src"]`, `addopts` and the markers, so a bare
`uv run pytest` collects the same tests as `uv run pytest tests/ -q`.
The `verify:py` script of `package.json` (the not-slow gate above) lands
with TST-001's package.json change, outside this directory.

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` runs `-m 'not slow'`, the full run is `uv run pytest tests/ -q` |
| `figure` | renders one of the figures cited by `main.tex` (none yet: FIG-001) |
| `section` | contract test of the suite's structure: references, figures, no-import |
