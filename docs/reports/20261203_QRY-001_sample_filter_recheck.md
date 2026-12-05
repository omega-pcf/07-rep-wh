# QRY-001 — the eight precision samples without a journal filter

| Field | Value |
|---|---|
| **id** | `QRY-001` |
| **title** | Re-run of the eight term-precision samples that carried no journal filter |
| **status** | report — executed, nothing changed in the repository |
| **date** | 2026-12-03 |
| **version** | 1.0 |

Scope: the defect behind `HAND-002` item 2. The registry
`rounds/v1/consultas_openalex.json` holds 19 `muestra` (sample) entries;
**eight** of them were executed without
`primary_location.source.type:journal` — indices 69, 72, 74, 76, 77, 80,
82, 85: structural realism, mathematical representation, Kant,
epistemology, falsifiability, landscape, metaphysics and ontology. The
other eleven carry the filter. Section 3.5 of the manuscript states that
samples were *always* drawn from journal articles.

## Method

Each filtered request is the shipped URL with exactly one change —
`filter=title_and_abstract.search:` becomes
`filter=primary_location.source.type:journal,title_and_abstract.search:`
— everything else byte-identical (`sample=20&seed=7&per_page=20`, `sample=25`
for index 72). A third request per term adds
`select=id,title,publication_year,abstract_inverted_index` and returned an
identical sample in all eight cases. The **pool** (the true total) is the
same URL without `sample` and `seed`, because with `sample` present
OpenAlex returns `meta.count = min(pool, sample)`, so the registry's
`muestra.total` fields are sample sizes, not totals. Requests were paced
about 1.2 s apart; the registry sends no `mailto`, so none was added.

## Result per term

| # | Term (dimension) | Shipped pool → today | Filtered pool → today | Sample overlap | New records | Relevant in the filtered sample | Exclusion status |
|---|---|---|---|---|---|---|---|
| 69 | structural realism | 33 → 32 | **4 → 4** (census) | 3/20 | 1 | 2 P of 4 | retained |
| 72 | mathematical representation | 908 → 996 | 140 → 176 | 0/25 | 25 | 1 P of 25 | retained |
| 74 | Kant | 304 → 282 | 103 → 101 | 1/20 | 19 | 1 clear P (+1 borderline) | retained |
| 76 | epistemology | 415 → 399 | 69 → 64 | 2/20 | 18 | 1 clear P (+3 borderline) | retained |
| 77 | **falsifiability** | 6,216 → 6,055 | 1,728 → 1,702 | 0/20 | 20 | **0 P, 0 borderline of 20** | **would flip to excluded** |
| 80 | landscape | 2,143 → 1,977 | 817 → 794 | 0/20 | 20 | 4 clear P (+3 borderline) | retained |
| 82 | metaphysics | 309 → 283 | 88 → 85 | 3/20 | 17 | 2 clear P (+2 borderline) | retained |
| 85 | ontology | 1,352 → 1,323 | 105 → 101 | 1/20 | 19 | 5 P (+3 borderline) | retained |

Classes (P relevant / C borderline / T technical / N irrelevant) follow the
round's own codebook `datos/libro_de_codigos.md`, judged from title and
abstract; six records per term had no abstract and were judged from the
title as the codebook prescribes.

### The one flip, and why it is not applied

For falsifiability the criterion as written is met — 0 relevant in a
sample of 20 journal records. But the round's own coded evidence points
the other way: `codificacion.json`, round `r2-incremento`, has
`testability` coded on **70 journal records with 6 relevant**, and
`non-empirical confirmation` 1 of 2. The flip therefore rests on one
20-record sample and contradicts a coded stratum of the same dimension.
It is reported as an inconsistency to resolve, **not** applied: no term
was excluded, and no file of the round was touched.

## Consequences for the paper

1. **`tab:dimensiones`** — seven of the eight rows cannot move: no status
   changes, so no term leaves or enters any vocabulary. Only the
   *Methodological* row is at risk, and only if an exclusion is applied at
   the granularity of the string that was sampled: dropping the whole
   tested group takes its `Terms` from **1,940 → ≈107** (today's index:
   1,789 → 107); dropping only the word `falsifiability` leaves `Terms`
   unchanged (1,789 → 1,789; with `falsifiable` too, 1,762). The same
   row's `Relevant ~190` would fall sharply either way, because stratum B
   of `estimacion_estratos.json` is 1,652 of the 1,865 journal records —
   essentially this term group — and contributes 145.1 of the 180.4
   estimate. That recomputation was **not** redone here: it needs the
   stratum re-sampled.
2. **Section 3.5** — the filter has to be stated for the precision
   samples, or *always* qualified: eight of the nineteen sample entries
   ran without it, and their pools are 30–60 % larger than the journal
   pools (epistemology 399 vs 64, metaphysics 283 vs 85, falsifiability
   6,055 vs 1,702; structural realism 32 vs 4, which triggers the
   *“or in all of them if there are fewer”* clause — a census of four).
   The round did it correctly elsewhere:
   `linea1_ciego/INSTRUCCIONES_PRECISION.md` and `ronda2_consultas.json`
   both build their URLs with the filter, which is why the recorded
   ontological and metaphysical precisions are internally consistent.
3. **Index drift, not only the filter** — re-running the *shipped* URL
   today returns a different sample than the one recorded, although
   repeated requests are byte-stable (three identical runs on index 76):
   overlap with the recorded sample is 9/20, 0/25, 1/20, 0/20, 0/20,
   0/20, 3/20, 1/20. Pool totals moved −3 % to +10 % between 30 October
   and today. Part of every shipped→filtered difference above is therefore
   index drift, not the filter alone.

## The requests executed

Base: `https://api.openalex.org/works?filter=` followed, for each term,
by one of (with `&sample=20&seed=7&per_page=20&select=title,publication_year`,
or `sample=25&per_page=25` for index 72; pools drop `sample` and `seed`):

| # | `title_and_abstract.search:` value |
|---|---|
| 69 | `("string theory" OR "quantum gravity") AND "structural realism"` |
| 72 | `("string theory" OR "quantum gravity") AND ("mathematical representation" OR "role of mathematics" OR "mathematics and physics" OR "unreasonable effectiveness" OR "physical reality" OR "mathematical structure")` |
| 74 | `("string theory" OR "quantum gravity") AND (Kant OR Kantian OR "a priori")` |
| 76 | `("string theory" OR "quantum gravity") AND (epistemology OR epistemological OR epistemic)` |
| 77 | `("string theory" OR "quantum gravity") AND (falsifiability OR falsifiable OR testability OR "non-empirical" OR "scientific method" OR "lost in math")` |
| 80 | `("string theory" OR "quantum gravity") AND (landscape OR anthropic OR multiverse OR "vacuum selection" OR swampland)` |
| 82 | `("string theory" OR "quantum gravity") AND (metaphysics OR metaphysical)` |
| 85 | `("string theory" OR "quantum gravity") AND (ontology OR ontological)` |

Each was executed three ways: as shipped, with the journal filter
prepended to the filter chain, and with the filter plus
`select=id,title,publication_year,abstract_inverted_index`. The registry's
own `conteo` rows for the eight chains were re-executed verbatim, and the
three methodological variants (final 1,789; without grouping 107;
grouped 1,702) were counted with the filter.

## Limits

- None of the eight shipped samples was ever coded: their titles occur
  only in the two registries. The recorded precisions (ontology 11 P of
  20, metaphysics 4 of 20, Kant 4 of 11) come from a different,
  journal-filtered file, `datos/linea1_ciego/lista_precision_terminos.json`.
  For the five terms with no recorded precision the shipped state is
  *included, precision never recorded*.
- The relevance screening is a single coder working from titles and
  abstracts — the same provisional status the manuscript gives model
  codings — with no second coder.
- `Relevant ~190` was not recomputed; only its stratum arithmetic and the
  `Terms` counts were quantified.
