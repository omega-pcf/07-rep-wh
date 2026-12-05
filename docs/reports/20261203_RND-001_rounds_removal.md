# RND-001 — removal of `rounds/` from the repository

| Field | Value |
|---|---|
| **id** | `RND-001` |
| **title** | Removal of the received round from the repository |
| **status** | applied |
| **date** | 2026-12-03 |
| **version** | 1.0 |

Scope: the operator's ruling that a received round is not a family
convention and does not belong in the tree. No sibling repository keeps a
`rounds/` directory; the one here was created when the zip was received
and was never fully ported. Provenance does not depend on it: the marker
that identifies the received material is recorded below and in `HAND-001`.

## Provenance (survives the removal)

| Property | Value |
|---|---|
| File | `articulo1_original.zip` — no version literal in the name |
| sha256 | `b75ca7bfa95d9978fc5395586155e8106ecf02b4267b124792b944fb48290967` |
| Received | 2026-12-02 08:26, committed as `5b02ebe chore: add manuscript sources as received` |
| Placed at build paths | `7433a1f chore(layout): place received sources at their build paths` |

## What the directory held, and what happened to it

| Class | Definition | Files | Bytes | Outcome |
|---|---|---:|---:|---|
| A | a copy of something already promoted to the build path | 0 | 0 | nothing to delete twice — sha256 of every round file against every non-round file found zero exact duplicates; the one genuine promotion (the English tex → `main.tex`) happened before `rounds/` existed |
| B | read by the test suite (the `FIXTURES` manifest) | 37 | 5,321,061 | **copied** into `tests/fixtures/` byte for byte, then the manifest repointed |
| C | no reader anywhere in the tree | 160 | 8,815,060 | **dropped** with the directory — the Spanish tex and its PDF, the English PDF, the protocol, the four `lote*` registries, the query snapshots, four backup codifications, the four analysis figures, and ten scripts nothing cites |
| | **total** | **197** | **14,136,121** | net after the copy: **−8,815,060 bytes** |

Nothing in `scripts/`, `src/`, `main.tex`, `citation.csl.json`,
`package.json` or the build ever read the directory: the only consumers
were the fixture manifest and prose.

## What the round's scripts became

| Round script | Covered by | Scope |
|---|---|---|
| `reproducir_estimaciones.py` | `instrument.harness` primitives (`wilson`, `krippendorff_alpha`, `stratified_estimate`) and six claim modules | section by section — estimates, periods and status, cross-queries, agreements, relations, territory |
| `reproducir_consultas.py` | `test_corpus_consultas` | the grammar half (URL, filter, `seed=7`) against the two shipped registries; the live re-query half is deliberately uncovered — the suite never consults OpenAlex |
| `fiabilidad.py` | `test_acuerdos` | the seven α of §3.5 and §4 |
| `saturacion.py` | `test_saturacion` | the 5 % stopping rule |
| `generar_registro_l2.py` | `test_consultas_l2` | the A.2 registry totals and the black-hole arithmetic |
| ten others | — | dropped with no port; nothing in the living tree names them except dated reports |

## How it was removed

1. `test(fixtures): copy the declared round fixtures into tests/fixtures/` —
   the 37 files with their sha256 pairs proven identical, the manifest and
   the contract repointed, `rounds` kept in the forbidden import roots.
2. This report.
3. `chore: remove rounds/ from the repository` — the directory, with the
   dead links and the false figure claim of the README rewritten in the
   same commit so no link to a removed file ever lands.

Gates after the removal: the suite, `validate` and a full build, which
proves the build never read the directory.
