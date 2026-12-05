# TST-001 reconnaissance — the delivered round as a port plan for the verification suite

| Field | Value |
|---|---|
| **id** | `TST-001` |
| **title** | TST-001 reconnaissance — the delivered round as a port plan for the verification suite |
| **status** | report only — a read-only reconnaissance and port plan; nothing applied |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: this repository (local only, no remote) — every file under `rounds/v1/`, `main.tex` and
`docs/` was read, and the round's scripts were **executed only in a scratch copy** (a `cp -a` of
`rounds/v1` outside the repository) so that nothing in the repository was created, edited or
committed; every command below was read-only against the repository. Written at commit `8796d18`.

## 0. What the harness already expects

* `pyproject.toml` already declares pytest: `dependency-groups.dev = ["pytest>=8.0"]`,
  `[tool.pytest.ini_options] testpaths = ["tests"]`, `pythonpath = ["tests/src"]`,
  `addopts = "--tb=short -p no:cacheprovider"`, markers `slow`, `figure`
  ("tests that render one of the five figures cited by main.tex") and `section`
  ("contract test of the suite's structure (references, figures, no-import)").
* `tests/` **does not exist yet**; `package.json` has **no `verify:py`** and
  `"verify": "pnpm run type-check"` only; `validate` already ends with `&& verify`, so it inherits
  `verify:py` for free once `verify` is extended.
* Family siblings show the exact conventions to copy:
  `05-granularity`, `05-kk-golden-throat`, `03-crystalline-worldsheet` all use
  `"verify:py": "uv run pytest tests/ -q -m 'not slow'"`, `tests/conftest.py`,
  `tests/src/<pkg>/constants.py|helpers.py|harness.py`, `tests/fixtures/`,
  and `tests/test_*.py` that parse `main.tex` with regexes
  (`02-odd-zeta/tests/src/oddzeta/harness.py` → `TEX_SOURCES = [REPO_ROOT/"main.tex", ...]`,
  "No helper here asserts or prints: assertions live in the tests").
* `docs/reports/20261202_PEND-001_wave_status.md` row `TST-001`: *"the round's scripts under
  `rounds/v1/datos/` are ported individually into `tests/`, each claim of the manuscript backed by
  a test; blocked by `MRG-001`"*. Row `FIG-001`: *"the manuscript carries no external figure
  (`\includegraphics` = 0, one TikZ diagram) and the registry in `scripts/figures/` is empty; the
  four analysis figures of the round stay under `rounds/v1/datos/figuras/` unless the author wants
  them in the document"* — verified: `main.tex` has one `tikzpicture` (lines 143–153) and no
  `\includegraphics`, and **does not `\input` any file** (the tables and the appendix are inlined).

### Ground truth about the two manuscripts

`reproducir_estimaciones.py` anchors its comparison on
`rounds/v1/articulo1_planteamiento_v1.tex` (the delivered Spanish version), **not** on `main.tex`.
I parsed all four results tables out of both files and compared them cell by cell:
`tab:dimensiones` (13 rows), `tab:periodos` (9), `tab:relaciones` (18), `tab:territorio` (48) are
**numerically identical** — differences are only labels, `,` vs `.` decimals and `\,` thousands.
⇒ the port re-anchors on `main.tex` with no loss of coverage; the Spanish tex must not be a
dependency of the suite.

### Execution evidence (scratch copy, `rounds/v1/` = 14 MB)

| script | exit | regenerated vs shipped |
|---|---|---|
| `reproducir_estimaciones.py` | 0 — *"88 de 88 cifras coinciden con el artículo"* | `datos/reproduccion_estimaciones.json` **byte-identical** |
| `datos/estimacion_estratos.py` | 0 | `estimacion_estratos.json` **byte-identical** |
| `datos/saturacion.py` | 0 | `saturacion_r2.json` **DIFFERS** (stale, see F2) |
| `datos/analisis.py` | 0 | `tablas/tab_dimensiones.tex`, `tab_periodos.tex`, `tab_pc1.tex` **byte-identical** |
| `datos/generar_apendice.py` | 0 | `tablas/apendice_A.tex` **byte-identical** |
| `datos/generar_tabla_territorio.py` | 0 | `tablas/territorio_A3.tex` **byte-identical** |
| `datos/exportar_muestras.py` | 0 | `muestras_r1.txt` **byte-identical** |
| `datos/candidatos.py` | **1 — `KeyError: 'https://openalex.org/W2166106924'`** | no output produced (see F3) |
| `datos/linea2/registro/fiabilidad.py` | 0 | `fiabilidad_resultados.json` **byte-identical** |
| `datos/linea2/registro/generar_registro_l2.py` | 0 (346 consultas) | `consultas_openalex_l2_2026-10-30.json` **byte-identical** |
| `datos/figuras.py`, `datos/cooccurrencias.py`, `datos/parsear_tinyfish.py`, `datos/linea2/registro/construir_registro_l2.py`, `reproducir_consultas.py` | not run (figure / filename clash / needs raw transcripts / needs network) | — |

---

## 1. Inventory — every script the round ships (15)

Columns: **In** = inputs (shipped JSON / network), **Out** = outputs, **Shipped?** = is the
output the round ships, **Det?** = deterministic without network,
** backs** = exact manuscript sentence + section (§ numbers = `main.tex` sections).

### 1.1 `rounds/v1/` (2)

---
**`reproducir_consultas.py`** (67 lines)
*Purpose:* replay every query of a registry against the live OpenAlex API and report the total's drift.
*In:* registry JSON (`consultas_openalex_2026-10-29.json` = 95 queries; `consultas_openalex.json` =
171 queries) + **network `https://api.openalex.org/works`**.
*Out:* a new dated `consultas_openalex_YYYY-MM-DD.json` (not shipped — the shipped
`consultas_openalex*.json` are the **inputs**, they carry no `registro_original` field).
*Shipped?* no replay output. *Det?* no (network; index changes by design).
*Backs:* §3.6 Reproducibility —
> "One script re-runs all the queries from those files and compares the totals, and others
> recompute the estimates, the intervals, and the inter-coder agreement."

and the filter sentence of §3.6:
> "All queries were made to the OpenAlex API with the filter `title_and_abstract.search`, which
> searches with stemming in title and abstract; the journal filter is `primary_location.source.type:journal`;
> the series use the filter `publication_year`; the grouping by journal,
> `group_by=primary_location.source.id`; and the samples, `sample` with `seed=7`."

**Classification: DEFER** (network-dependent, no shipped replay output; the drift report of
§3.6 *"differences are reported, not corrected"* has no fixture). *Carve-out:* the URL/filter/seed
grammar of that sentence **is** fixture-testable against the shipped registries — put it in
`test_reproducibilidad.py` (see §3), leaving the live replay out of `verify:py`.

---
**`reproducir_estimaciones.py`** (226 lines)
*Purpose:* recompute every published figure (stratified estimates, Wilson intervals, Krippendorff
alphas, period series, publication-status percentages) from the codifications and counts, and
compare each one with the printed article; writes a JSON report and exits 1 on any mismatch.
*In (all shipped, no network):* `datos/linea1_ciego/{codificacion_ciega.json,
rondaC_resultados_ciego.json, pc1_ciego.json, toy/toy_codif_c1.json, toy/toy_codif_c2.json,
l1_fiabilidad_agente4.json, lista_recodificacion_l1.json, series_periodos_metodo.json,
final_series_lugares_ciego.json}`, `datos/{ronda2_resultados.json, linea2/codificacion_l2.json}`,
`datos/linea2/registro/{codificacion_l2_muestras_2026-10-30.json, lista_muestras.json,
codif_sec20_2026-11-01.json, codif_lote_6.json, codif_metodos_teorias_2026-11-01.json,
codif_metodos_incremento_ms_2026-11-01.json, fiabilidad_agente5.json, recod_S_A.json,
recod_S_B.json, lista_recodificacion_S.json, fiabilidad_2026-11-01_codificador2.json}`,
anchor tex `articulo1_planteamiento_v1.tex`.
*Out:* `datos/reproduccion_estimaciones.json` (88 checks, **0 failures**) — **shipped**.
*Det?* yes (pure json+math; verified byte-identical re-run).
*Backs (the whole numeric Results):*
* §4.1 — "All the figures come from the same procedure: the final definitions of each dimension of
  the vocabulary … estimated by strata with blind-coded samples … (inter-coder agreement
  **α=0.90**; Table `tab:dimensiones`). No work in the full corpus (**55,094**) treats the subject
  from critical realism or from the theory of representation of the humanities…"
* Table `tab:dimensiones` caption — "… (OpenAlex, October 30, 2026). Per thousand: relevant articles
  per thousand journal articles of the base corpus (**26,546**) …"
* `tab:dimensiones` footnote — "The strata of the estimate were defined with the totals of the
  OpenAlex connector, which differ in three dimensions: vacuum selection, **1,754**; methodological,
  **1,865**; ontological, **497**."
* §4.1 — "its inter-coder agreement was **α=0.65 over 21 records**" / "about **880** relevant
  journal articles" / "about **210** … about **190**" / "about **140** … **47** … **40** … **36**" /
  "about **17** relevant journal articles, roughly **0.6** per thousand"
* §4.1 — "In a random sample of **20** of them, **two** treat the relation … **three** treat it
  partially, **ten** use the terms in passing, and **five** are speculative frameworks: about **4**
  relevant works in journals." + "`S∧U∧R` are **38** of the **1,284** of `S∧U` (**3.0%**)" +
  "about **178 (144–204)** build or use one, and about **5 (1–26)** treat the toy model as an
  object of study"
* Table `tab:periodos` (7 dimensions × 3 periods + change ratios, base row 6,601/7,562/6,956)
* §4.1 CQ2 — "the proportion in journals ranges from **44%** in vacuum selection to **30%** …
  **28%** … **18%** and **17%** … **26,546** of the **55,094** … **48%**"
* Table `tab:relaciones` (10 estimates + CIs, census **17**, "Hilbert–Pólya … **38**",
  "Proved separations, mentioned **46 (8–215)**")
* Table `tab:territorio` — all **46** rows, "filas que no coinciden = []" and
  "secciones con trabajos pertinentes = **43**" (§4.2: "of the **46** MSC2020 sections searched,
  **43** have relevant works")
* §4.2 CQ4 — "In zeta, use as a technique predominates (**19 of 26** works in the sample)"
* §4.2/§4.3 — "agreement on the class **α=0.75**", "**α=0.69**", "…insufficient (**α=0.58**)",
  "Of the **803** works of the relation class in the samples, **four** invoke a proved separation …
  and **none** raises circularity", "α=0.61 in Line 2 and 0.76 in Line 1" (§3.5)

**Classification: PORT** — this is the spine of the suite.
**Fixtures:** the JSON list above (all under `rounds/v1/datos/`), **plus the `main.tex` anchors**
(the port must replace the `articulo1_planteamiento_v1.tex` regexes with `main.tex` ones).

### 1.2 `rounds/v1/datos/` (10)

---
**`analisis.py`** (36) — builds the Spanish tables `tablas/{tab_dimensiones,tab_periodos,tab_pc1}.tex`
from `estimacion_estratos.json`, `final_series_lugares.json`, `pc1_final.json`, `codificacion.json`,
`ronda3_resultados.json`. Deterministic; outputs **shipped** and byte-identical.
*Backs:* nothing in `main.tex` — those `.tex` files are **not `\input`** by the manuscript (the
tables are inlined and translated).
**Classification: FIGURE** (a writer; goes to `scripts/figures/`, never imported by a test; the
tests parse the equivalent numbers out of `main.tex` instead).

---
**`candidatos.py`** (58) — inductive candidate extraction (keywords of the intensive sources +
2–3-grams of the P records, ≥2 documents, not a seed) → `candidatos_r2.json`.
*In:* `ronda1{,b,c,d}_resultados.json`, `vocabulario.json`, `codificacion.json`, `ronda1c_resultados.json`.
*Out:* `candidatos_r2.json` (structure `{"<dim>": {"n_docs":…, "candidatos":[{candidato,docs,ids}]}}`)
— **shipped**, but **the script now crashes** (`KeyError: W2166106924`: a coded record that is not in
any `ronda*_resultados.json`), so the shipped file is **not regenerable**.
*Backs:* §3.4 "Construction of the vocabulary", criteria 3–4 (prose only, no number).
**Classification: DEFER** — no manuscript number to back, and the shipped output cannot be
reproduced (F3).

---
**`cooccurrencias.py`** (37) — alternative 1–3-gram candidate extractor (same inputs) that writes
**the same filename** `candidatos_r2.json` with a *different* schema
(`{"<dim>": {"n_pertinentes":…, "candidatos":[[grama,f]]}}`). Not the schema of the shipped file ⇒
its output is not shipped.
*Backs:* §3.4 criterion 3 (prose only).
**Classification: DEFER** — no manuscript statement; would clobber a shipped fixture.

---
**`estimacion_estratos.py`** (40) — stratified estimate (A seeds / B increment / C field vocabulary)
with Wilson intervals, from the **non-blind** `codificacion.json` + `rondaC_resultados.json` +
`ronda2_resultados.json` → `estimacion_estratos.json`. Deterministic, output **shipped**, byte-identical.
*Contradiction risk:* its `pert_total` values (epistemologica 35.8, representacional 14.0,
formativa 27.2, metodologica …) are the **discarded first pass**, not the published blind figures
(47, 17, 36, 190) — §3.5: *"A first classification, made by a model that knew the hypothesis, was
discarded for that reason"*.
*Backs:* no `main.tex` number (the manuscript prints only blind estimates).
**Classification: DEFER** — deterministic and shipped, but every number it produces was superseded
by the blind coding; a test would only pin a discarded intermediate.

---
**`exportar_muestras.py`** (31) — dumps the r1 sample records (id/year/source/title/abstract) to
`muestras_r1.txt` for the coders. Deterministic, output **shipped**, byte-identical.
*Backs:* §3.6 *"each sample, with the identifiers of its records and their coding"* — but the file
carries no assertion of its own.
**Classification: DEFER** — no manuscript statement with a number; the identifiers it exports are
already asserted through `codificacion_ciega.json`.

---
**`figuras.py`** (83) — matplotlib writer of the four round figures
`figuras/f1_dimensiones`, `f2_embudo`, `f3_dicho_no_dicho`, `f4_series` (PDF+PNG).
*In:* `linea1_ciego/estimacion_estratos_ciega.json`, `linea1_ciego/pc1_final_ciego.json`,
`linea2/registro/estimaciones_muestras_2026-10-30.json`, `linea1_ciego/series_periodos_metodo.json`
(plus two hard-coded constants 26,546 / 1,284 / 38 / 4 in the funnel).
*Out:* shipped under `rounds/v1/datos/figuras/`.
*Backs:* **nothing** — `main.tex` has 0 `\includegraphics` (FIG-001: author's decision pending).
**Classification: FIGURE** (writer → `scripts/figures/`; never imported by a test; a test may only
parse a number out of `main.tex`, and there is none for these figures).

---
**`generar_apendice.py`** (61) — writes `tablas/apendice_A.tex` (the vocabulary matrices of both
lines, `tab:matriz` / `tab:matriz2`).
*In:* `linea1_ciego/vocabulario_ciego.json`, `linea1_ciego/final_series_lugares_ciego.json`,
`linea2/registro/{definicion_consultas_l2.json, estimaciones_muestras_2026-10-30.json,
_res_S_raw.json, _res_BH_raw.json}`, `linea2/vocabulario_l2.json`. Deterministic, output
**shipped**, byte-identical. Not `\input` by `main.tex` (inlined and translated as A.1).
**Classification: FIGURE** (writer; the tests parse the inlined appendix tables of `main.tex`).

---
**`generar_tabla_territorio.py`** (32) — writes `tablas/territorio_A3.tex` (Spanish copy of
`tab:territorio`) from `definicion_consultas_l2.json` + `estimaciones_muestras_2026-10-30.json`.
Deterministic, output **shipped**, byte-identical.
**Classification: FIGURE** (writer; its numbers are asserted by `reproducir_estimaciones`'s T5 check,
which the port re-expresses against `main.tex`).

---
**`parsear_tinyfish.py`** (115) — parses TinyFish/MCP `fetch_content` transcripts (and session
`.jsonl` transcripts) into `ronda*_resultados.json`, stripping `api_key`, attaching abstracts.
*In:* transcript files **not shipped** for `ronda1{,b,c,d}` (only
`datos/rondaC_resultados_tinyfish.json` is shipped); `RONDA` env var selects the round.
*Out:* `ronda*_resultados.json` — shipped (but produced earlier, by other inputs).
*Backs:* the corpus totals indirectly (§4.1 "55,094"; appendix A.2 "the full log … accompanies the
data"), but no assertion of its own.
**Classification: DEFER** — deterministic *given its inputs*, but the raw transcripts for the rounds
the manuscript cites are not shipped, so there is no fixture for an end-to-end test; only
`rondaC_resultados_tinyfish.json` could back one.

---
**`saturacion.py`** (27) — implements the stopping rule of §3.4:
estimated relevant increment / dimension estimate < 5 % → `satura` flag, per dimension, from
`codificacion.json` + `ronda2_resultados.json` → `saturacion_r2.json`.
Deterministic (sorted candidate iteration); output **shipped but stale** (F2).
*Backs:* §3.4 — "Expansion stopped when a round contributed fewer than **5%** new relevant works to
the dimension, or after four rounds."
and Table `tab:dimensiones` caption — "**All dimensions saturate.**"
**Classification: PORT** (fixture: `codificacion.json`, `ronda2_resultados.json`; the caption is the
anchor) — and it is the script that produces finding **F1**.

### 1.3 `rounds/v1/datos/linea2/registro/` (3)

---
**`construir_registro_l2.py`** (33) — builds an L2 query registry from
`definicion_consultas_l2.json` + a counts file, in the `reproducir_consultas.py` format
(`{"clave", "solo_revista", …}`). *In:* `definicion_consultas_l2.json`, argv counts JSON.
*Out:* argv output path — **no shipped file has this schema** (the shipped registry has
`{"id","estrato",…}` = the other generator's schema); also a fragile `sys.argv[0]` path hack.
*Backs:* nothing.
**Classification: SKIP** — superseded by `generar_registro_l2.py`, no shipped output, no manuscript
statement.

---
**`generar_registro_l2.py`** (39) — builds `consultas_openalex_l2_2026-10-30.json`
(346 exact URLs, no key, BH stratum computed as `(BH ∧ q) − (BH ∧ S ∧ q)`).
*In:* `definicion_consultas_l2.json`, `_res_S_raw.json`, `_res_BH_raw.json` (all shipped).
*Out:* `consultas_openalex_l2_2026-10-30.json` — **shipped**, byte-identical re-run.
*Backs:* appendix **A.2** (`tab:consultas`) L2 rows — verified in the fixture:
`base:S` 107,621 / **58,996** (matches "Base corpus S in journals: **58,996**" in the
`tab:relaciones` caption and "$S$ & 107,621 & 58,996" in `tab:consultas`);
`base:BH` 164,634 − `BH_y_S` 11,860 = **152,774**; journal 96,161 − 5,792 = **90,369**;
`disc:adscft` **7,937 / 4,158**; `disc:hilbert_polya` **866 / 38**;
and §3.6's URL grammar.
**Classification: PORT** (fixture: `definicion_consultas_l2.json`, `_res_S_raw.json`,
`_res_BH_raw.json`, and the generated registry itself as the shipped output).

---
**`fiabilidad.py`** (43) — Krippendorff nominal alpha between the two L2 coders (class, R-vs-not-R,
lados, uso) over `fiabilidad_agente5.json` + `codificacion_l2_muestras_2026-10-30.json` +
`recod_S_{A,B}.json` → `fiabilidad_resultados.json`. Deterministic, output **shipped**,
byte-identical (`alfa_uso = 0.686` → prints **0.69**).
*Backs:* §4.2 — "agreement on the class **α=0.75**", "Inter-coder agreement on this criterion is
**α=0.69**", "… insufficient (**α=0.58**)".
**Classification: PORT** — merge into the agreement test module (§3).

---

## 2. Classification counts

| class | count | scripts |
|---|---|---|
| **PORT** | **4** | `reproducir_estimaciones.py`, `datos/saturacion.py`, `datos/linea2/registro/generar_registro_l2.py`, `datos/linea2/registro/fiabilidad.py` |
| **DEFER** | **6** | `reproducir_consultas.py` (network, no shipped replay), `datos/estimacion_estratos.py` (ships output but backs only the discarded pass), `datos/candidatos.py` (crashes; no manuscript number), `datos/cooccurrencias.py` (no manuscript number; clobbers a fixture), `datos/exportar_muestras.py` (no assertion), `datos/parsear_tinyfish.py` (raw transcripts not shipped) |
| **FIGURE** | **4** | `datos/figuras.py`, `datos/analisis.py`, `datos/generar_apendice.py`, `datos/generar_tabla_territorio.py` |
| **SKIP** | **1** | `datos/linea2/registro/construir_registro_l2.py` |
| **total** | **15** | 2 in `rounds/v1/`, 10 in `datos/`, 3 in `datos/linea2/registro/` |

The four FIGURE scripts must move to `scripts/figures/` (the registry in `scripts/figures/` is
empty today) and no test may import them; the four PORT scripts are **not imported either** — each
test owns its computation, and the port copies the *algorithm* (Wilson, Krippendorff, stratified
estimate) into `tests/src/…/harness.py`, asserting values parsed from `main.tex`.

---

## 3. Proposed `tests/` layout

```
tests/
  README.md                     # what each module backs, and the anchor convention
  conftest.py                   # collection hook for the `section` contract test (pattern: 05-granularity)
  fixtures/                     # ONLY files not already shipped; see below
    consultas_openalex.json     # ← symlink or copy of rounds/v1/consultas_openalex.json (registry for URL grammar)
  src/instrument/
    __init__.py
    constants.py                # neutral shared numbers: Z=1.96, TOL_ROUND=5, BASE_JOURNAL=26546,
                                #   BASE_ALL=55094, N_SECTIONS=46, sample sizes (20/50/77), seed=7
    harness.py                  # REPO_ROOT, MAIN_TEX, read_manuscript(), table_rows(label),
                                #   row(label, key) regex anchors, load_fixture(relative to rounds/v1),
                                #   wilson(p,n), krippendorff_alpha(pairs), stratified_estimate(...)
                                #   (mirrors 02-odd-zeta: "No helper here asserts or prints")
  test_contract.py              # marker `section`: no test imports anything under rounds/ (walks
                                #   sys.modules + AST), every \testref target exists (once added),
                                #   figure writers live in scripts/figures/, fixtures resolve
  test_corpus_consultas.py      # ← PORT of reproducir_consultas (URL/filter/seed grammar only)
  test_dimension_estimates.py   # ← PORT of reproducir_estimaciones §Línea 1 (T3) + estimacion rules
  test_periodos_estatus.py      # ← reproducir_estimaciones §periodos + §estatus
  test_cruces_l1.py             # ← reproducir_estimaciones §S∧U∧R / §S∧T
  test_acuerdos.py              # ← reproducir_estimaciones §acuerdo L1+L2  +  PORT of fiabilidad.py
  test_relaciones.py            # ← reproducir_estimaciones §T4 + §PC4/PC7/PC8
  test_territorio.py            # ← reproducir_estimaciones §T5 (46 rows, 43 with works)
  test_saturacion.py            # ← PORT of saturacion.py (stopping rule + the caption claim)
  test_consultas_l2.py          # ← PORT of generar_registro_l2.py (registry totals + BH arithmetic)
```

**Merges (one script → several modules, several scripts → one module):**
* `reproducir_estimaciones.py` is **split** across `test_dimension_estimates`, `test_periodos_estatus`,
  `test_cruces_l1`, `test_acuerdos`, `test_relaciones`, `test_territorio` — one module per manuscript
  statement, each owning its own computation (the script's monolithic `comprobar()` loop is exactly
  what the contract forbids: one failure hides the rest, and it prints instead of asserting).
* `fiabilidad.py` **merges into** `test_acuerdos.py` (its three alphas are three of the seven alpha
  assertions; the helper `krippendorff_alpha` lives once in `harness.py`).
* `estimacion_estratos.py`, `saturacion.py` and `reproducir_estimaciones.py` share the same
  stratified-estimate + Wilson code → one helper, three test modules.
* `generar_registro_l2.py` + `reproducir_consultas.py` (grammar part) → `test_consultas_l2.py` /
  `test_corpus_consultas.py` share the URL builder in `harness.py`.

**Fixtures:** tests read the shipped JSON **in place** under `rounds/v1/` (they are committed data of
the round, and `docs/witness-contract.md` treats `tests/` + the census as the verification layer);
`tests/fixtures/` holds only things the round does not ship — here that is **nothing** in batch 1
(the registry is shipped). Contract rule to honour: *a script that hits the OpenAlex API is tested
against the JSON the round already ships*, i.e. `reproducir_consultas.py` never runs; its registry
`rounds/v1/consultas_openalex.json` **is** the fixture.

**Anchor convention:** each assertion regexes the sentence it backs in `main.tex`
(e.g. `No work in the full corpus \(55,094\)`, `base corpus \(26,546\)`, `α=0.90`, `α=0.75`,
`about 880 relevant journal articles`, `19 of 26 works`, `four invoke a proved separation`,
`of the 46 MSC2020 sections searched, 43 have relevant works`, `All dimensions saturate.`,
`55,094 & 26,546`, `107,621 & 58,996`), then recomputes the value from the fixture and asserts the
parsed equals the computed — so a rephrased sentence forces the anchor update in the same commit.

**`package.json` changes (exact):**
```jsonc
// scripts — add:
"verify:py": "uv run pytest tests/ -q -m 'not slow'",
"test": "uv run pytest tests/ -q",
// scripts — replace:
"verify": "pnpm run type-check && pnpm run verify:py"
// unchanged, already correct: "validate": "… && pnpm run verify"  (inherits verify:py)
```
No `verify:lean` (LEAN-001: not applicable). `pyproject.toml` needs **no** change
(`testpaths`, `pythonpath=tests/src`, markers already declared); `uv` already provides pytest through
`dependency-groups.dev`. Optional: `witness:inventory`/`counts` rows are not touched here
(`docs/counts.md` "grows its counters with TST-001").

---

## 4. Honest gaps — statements with NO test backing after this batch

1. **§3.6 single-string vs two-filters check** — "in a check made on November 3, the representational
   dimension gave **365** journal articles with a single string---**368** on October 30---… and
   **377** with two filters, and the epistemological dimension gave **92** and **93**", plus "the
   comparison made on **November 21** … gave the same total". **No fixture ships either check**
   (searched every JSON in `rounds/v1/`: no query with total 377; the 365 is not stored as a total).
2. **Appendix A.2 row `$S` AND "critical realism" … `1 & 1`** — only the *All* side (1) exists in
   `consultas_openalex*.json`; the journal side (1) has no shipped record.
3. **"46 of the 63 MSC2020 sections"** — 46 is fixture-backed
   (`definicion_consultas_l2.json` → `secciones_MSC` = 46, verified); the **63** is an external
   property of MSC2020 with no fixture.
4. **The four round figures** (`f1`–`f4`) — no `main.tex` anchor exists (FIG-001, author's decision);
   until the author puts a figure in the document, no test can parse one.
5. **"All dimensions saturate"** (caption of `tab:dimensiones`) — fixture exists but **contradicts**
   the claim (F1); the test must be written red and resolved by the author, not by us.
6. **§3.5 "An additional coder classified a 20% subsample"** — the shipped subsamples are
   170/924 = **18.4 %** (Line 1) and 417/1,752 = **23.8 %** (Line 2); there is no exact 20 % to
   assert, only "≈20 % within ±4 points".
7. **§3.4 external-seed consultation dates** ("consulted on October 29 and 30, 2026"; MSC2020
   "verified … on October 30, 2026") — prose metadata, only partially in `vocabulario.json`.
8. **§3.6 "One script re-runs all the queries … and compares the totals"** — the *act* of replaying
   is DEFER (network); only its URL grammar is testable offline.

---

## 5. FINDINGS — scripts that contradict, or fail to reproduce, numbers the manuscript prints

> **F1 (loud). `saturacion.py` contradicts the caption "All dimensions saturate."
> (`main.tex` line 366, Table `tab:dimensiones`).**
> The shipped `rounds/v1/datos/saturacion_r2.json` — the script's own output — records
> `satura: false` for **4 of the 7 dimensions**:
> `seleccion_vacio` 43.5 %, `metodologica` **804.3 %** (692.1 % on re-run), `ontologica` 24.8 %,
> `formativa` **160.0 %**; only `metafisica` (3.9 %), `epistemologica` (0.0 %) and
> `representacional` (0.0 %) satisfy the <5 % rule. Re-running the script reproduces the same four
> `false` flags. The protocol agrees that this must be *reported* —
> `PROTOCOLO_EXTENSIVO_v1.md` §3.4: *"si no se cumple, el estimado se reporta como cota inferior"*,
> §"Exclusiones y saturación (qué se excluyó y por qué; **qué no saturó**)", and the to-do list
> *"Límites (Discusión): actualizar al procedimiento final (… **rondas sin saturar** …)"*.
> The **only** support for "all saturated" anywhere in the round is a free-text field,
> `vocabulario.json → cierre_expansion.estado = "todas las dimensiones saturadas"`, whose own
> `ronda4` note describes only the *methodological* dimension. Either the caption is wrong, or
> "saturate" here means "stopped by the four-round cap", which is not what the caption says and not
> what `saturacion.py` computes. **A `test_saturacion.py` written honestly is red on day one.**

> **F2 (loud). The shipped `saturacion_r2.json` is stale relative to `codificacion.json`.**
> Re-running `saturacion.py` in a copy changes `metodologica → candidatos[3] (testability)` from
> `P:2, n:20, pert_est:164.9` to `P:6, n:70, pert_est:141.3`, `incremento_pert_est 168.9 → 145.3`,
> `pct 804.3 → 692.1`. Everything else is byte-identical. So a
> "regenerate and diff" test on this script fails today: the delivered output was computed against
> an older codification file (the round was delivered with `codificacion.json` recoded afterwards).

> **F3. `datos/candidatos.py` no longer runs against the delivered data.**
> `KeyError: 'https://openalex.org/W2166106924'` at `docs[c['dimension']][c['id']] = txt(regs[c['id']])`
> — a record in `codificacion.json` is absent from every `ronda*_resultados.json`. The shipped
> `candidatos_r2.json` therefore cannot be regenerated, and `cooccurrencias.py` would overwrite it
> with a different schema. Neither backs a manuscript number, so nothing printed is at risk — but
> the pair is not portable as-is.

> **F4. The "full log" the appendix promises disagrees with the table it documents.**
> Appendix A.2 (`main.tex` line 922): *"Queries to the OpenAlex API of October 30, 2026 … The full
> log---each query with its URL, date, and total---accompanies the data."* The shipped registry
> `rounds/v1/consultas_openalex.json` (fecha `2026-10-29 / 2026-10-30`) carries, for the *same query
> strings*:
>
> | query | registry total | `main.tex` `tab:consultas` |
> |---|---|---|
> | base corpus S (all / journal) | **55,067 / 26,543** | **55,094 / 26,546** |
> | `S∧U` (all / journal) | **6,500 / 1,281** | **6,508 / 1,284** |
> | `S∧U∧R` | 416 (6-term R string) | 385 (20-term final R) |
> | epistemology query | old string incl. `OR "toy model" OR "effective field theory"`, totals 9,345/3,492 | final definition, Terms = 92 |
>
> The manuscript's numbers come from `ronda1_resultados.json` (`base revista 26546`, `base todos
> 55094`, fecha `2026-10-30`) and `pc1_final.json` (`368/1310`, `1284/6508`, `38/385`, fecha
> `2026-10-30`), which are the fixtures the tests must use. `reproducir_consultas.py`, however, is
> driven by the registry that carries the **old** totals, so its "comparison with the original"
> baseline is not the printed table. Not an error of the manuscript (a dated snapshot), but a
> fixture-selection trap: **a test that picks `consultas_openalex.json` for the corpus size will
> contradict `main.tex` by 27 records.**

> **F5 (soft). The "20 % subsample" of §3.5 is 18.4 % and 23.8 %** in the shipped codifications
> (170 of 924 blind L1 records; 417 of 1,752 L2 sample records). Assert it as an interval or as the
> exact counts (170, 417), never as 0.20.

> **F6 (informational). `estimacion_estratos.py` reproduces the discarded first pass.** Its
> `pert_total` values (epistemological 35.8, representational 14.0, formative 27.2 …) differ from
> the published blind estimates (47, 17, 36) by design — §3.5 says that classification was
> discarded. Do not port it as a check of the printed table.

---

## 6. Five statements with the highest verification value for a first batch

1. **Table `tab:dimensiones`** — 8 stratified estimates + 8 Wilson intervals + 8 per-thousand
   figures + the strata-footnote totals (1,754 / 1,865 / 497) + the two zeros (critical realism,
   theory of representation). This is the paper's headline table; it is fully computable from
   `codificacion_ciega.json` + `rondaC_resultados_ciego.json` + `ronda2_resultados.json`
   (module `test_dimension_estimates.py`).
2. **Table `tab:relaciones`** — the 10 Line-2 estimates with intervals, the census row (17),
   the four zeros, Hilbert–Pólya 38, "Proved separations 46 (8–215)" and the `4 of 803` row
   (module `test_relaciones.py`, fixtures `lista_muestras.json`,
   `codificacion_l2_muestras_2026-10-30.json` + the four recoding files).
3. **The agreement set** — α = 0.90 (n=170), 0.65 (n=21), 0.76 (L1 first pass), 0.75 (n=417),
   0.69, 0.58, 0.61 (n=500), plus the two auxiliary 1.00/0.15 (n=18/9) and toy 9/10, 8/13
   (module `test_acuerdos.py`; `fiabilidad.py` merged here). These are the numbers that license
   every other result ("its agreement is reported with each result", §3.5).
4. **Corpus and query sizes** — `main.tex` "No work in the full corpus (**55,094**)",
   "26,546 of the 55,094 … **48%**", `tab:consultas` rows (55,094/26,546 · 1,310/368 ·
   6,508/1,284 · 385/38 · 582/247 · 7,937/4,158 · 866/38 · 107,621/58,996 ·
   152,774/90,369 · 3/0), and the BH arithmetic 164,634−11,860 / 96,161−5,792
   (modules `test_corpus_consultas.py` + `test_consultas_l2.py`; fixtures `ronda1_resultados.json`,
   `pc1_final.json`, `registro_toy_2026-11-03.json`, `consultas_openalex_l2_2026-10-30.json`,
   `l2_separaciones_precisas.json`, `_res_S_raw.json`).
5. **Table `tab:territorio`** — all 46 rows (S-journal, BH-journal, estimate, CI) and the summary
   "of the 46 MSC2020 sections searched, 43 have relevant works" (module `test_territorio.py`;
   the delivered check already reads these rows out of the article and finds 0 mismatches).

*Close behind, and deliberately first-batch-adjacent:* `test_saturacion.py`, because it is the one
test that starts **red** (F1) and forces the author's decision on the caption.
