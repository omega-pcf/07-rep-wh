# DEC-001 — decisions that belong to the principal author

| Field | Value |
|---|---|
| **id** | `DEC-001` |
| **title** | Decisions that belong to the principal author: the remnants of the first merge |
| **status** | open — awaiting the principal author |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: the items the merge cannot settle, because they are decisions about
the manuscript or about a reference of the manuscript. Every row states the
question, the evidence behind it, the options, and an empty **Ruling**
cell. Nothing here is applied to `main.tex` or to `citation.csl.json`
before that cell is filled; the rows are ordered by what the document
prints first.

## A. Rows that need his word

| # | Site | Question | Evidence | Options | Ruling |
|---|---|---|---|---|---|
| A1 | Caption of `tab:dimensiones`: *“All dimensions saturate.”* | Is the caption correct, or does it mean something else? | The round's own script (`saturacion.py`) writes `satura: false` for **4 of 7** dimensions in the output it ships (`seleccion_vacio` 43.5 %, `metodologica` 804.3 %, `ontologica` 24.8 %, `formativa` 160.0 %); only `metafisica`, `epistemologica` and `representacional` satisfy the <5 % rule. `PROTOCOLO_EXTENSIVO_v1.md` §3.4 asks for the estimate to be reported as a lower bound when the rule fails and for a section on *“qué no saturó”*. The only support for “all saturated” in the round is a free-text field (`vocabulario.json → cierre_expansion.estado`). | (i) correct the caption; (ii) state that *saturate* here means *stopped by the four-round cap*; (iii) report the four dimensions as lower bounds with the protocol's section || **ruled — E1** |
| A2 | §3.5: *“An additional coder classified a 20 % subsample.”* | Keep the round number or state the measured one? | The shipped codifications give 170/924 = **18.4 %** (Line 1) and 417/1,752 = **23.8 %** (Line 2); there is no exact 20 % to assert. | (i) “about 20 %”; (ii) the exact counts; (iii) leave as it stands || **ruled — E2** |
| A3 | Title page: `\subjclass` (MSC 2020) | Which classification codes? | The delivered source carries none; the family's rule is that a code is proposed with its official title verified against the AMS MSC2020 list and that the paper's centre of gravity leads the primaries. | A proposal with verified codes accompanies this report || **ruled — E3** |
| A4 | Record `tamayo2009` (*El proceso de la investigación científica*, 5th ed.) | Which year? | Limusa's own catalogue lists the edition **without a year**; Google Books dates it 2014; citations in the literature give 2009; other catalogues give c2011 and ©2012. The record currently carries 2009 with the discrepancy in `note`. | (i) keep 2009 with the note; (ii) adopt 2014 || **ruled — E4** |
| A5 | Record `programa` (*Articles of the program … In preparation*) | Is a date required? | No authority can hold an unpublished work in preparation; the record carries no `issued` and a note saying so. | (i) keep as it stands — no action possible; (ii) give the year of the programme's own publication, when there is one || **ruled — E5** |
| A6 | §3.5, *Samples*: “The samples were drawn with the random sampling function of OpenAlex and seed 7, **always from journal articles**.” | Does the claim hold for every sample? | The Line-1 registry carries **eight** `muestra` queries with no journal filter at all — structural realism, mathematical representation, Kant, epistemology, falsifiability, the landscape, metaphysics and ontology (the term-precision samples); the round-1 samples are all journal-filtered. | (i) restrict the claim to the strata samples; (ii) confirm the eight were drawn from journals anyway and keep it; (iii) leave || **ruled — E6** |
| A7 | Appendix A.2, preamble: “Queries to the OpenAlex API **of October 30, 2026**” | Is one date right for a table whose rows carry three? | The same table dates its `$S\wedge T$` row *November 3, 2026* and its Hilbert–Pólya row *October 31*; §4.1 and the caption of `tab:dimensiones` also date October 30. | (i) “of October 30 to November 3, 2026”; (ii) drop the date from the preamble; (iii) leave || **ruled — E7** |
| A8 | `tab:dimensiones`, per-thousand column | One precision for the whole column? | The row of $S\wedge U\wedge R$ prints **0.15** and the toy-model row prints **0.2**; under the round's own rule (`round(1000·estimate / 26,546, 1)`) both print at one decimal, so 0.15 and 0.19 become 0.2 and 0.2. Both are correct roundings of their own value. | (i) one decimal everywhere; (ii) two decimals everywhere; (iii) leave || **ruled — E8** |
| A9 | The page format | Letter or A4? | The conversion adopted the family class `\documentclass[11pt,reqno]{amsart}`, which carries no `a4paper` option, so the pdf is now US letter (612×792) where the delivered source was A4 (595×842); the page count fell from 59 to 57, and part of that is the paper itself. The sibling repositories print letter. | (i) keep letter, with the family; (ii) add `a4paper` back, one token; (iii) leave to the journal's requirement || **ruled — E9** |

## B. Where the round's data and the printed text disagree — reported, not applied

These are recorded so the author sees them; the handling column is what the
verification suite does, not a change to the manuscript.

| # | Item | What the data says | What the manuscript prints | Handling |
|---|---|---|---|---|
| B1 (A1) | Saturation | 4 of 7 dimensions `satura: false` | “All dimensions saturate.” | the test asserts what the script computes; it starts red and closes with A1 |
| B2 | `saturacion_r2.json` is stale | re-running against the delivered `codificacion.json` moves `metodologica` from `P:2, n:20` to `P:6, n:70` (804.3 % → 692.1 %) | the printed table comes from the blind estimates, not from this file | the test computes from the codification, never from the stale output |
| B3 | `candidatos.py` no longer runs | `KeyError: 'https://openalex.org/W2166106924'` against the delivered data; its JSON cannot be regenerated | it backs no printed number | not ported; reported here |
| B4 | Fixture trap of ±27 records | the registry the appendix calls the “full log” carries 55,067 / 26,543 for the base corpus, the table prints 55,094 / 26,546 | the table is right: its values come from `ronda1_resultados.json` and `pc1_final.json` | the tests read those two files; the registry is used only for the query grammar |
| B5 (A2) | The 20 % subsample | 18.4 % and 23.8 % | “20 %” | closes with A2 |
| B6 | `estimacion_estratos.py` | reproduces the discarded first pass (35.8 / 14.0 / 27.2 …) | the published blind estimates (47 / 17 / 36) | not ported as a check: §3.5 says that classification was discarded |

## C. Closed by measurement

- **Entries the manuscript never cites.** An extraction first reported nine
  of them; it counted only `\cite{…}` and missed `\cite[…]`, the form the
  manuscript uses for a page or a part reference. Counting every cite form
  gives 299 occurrences and 199 distinct keys — exactly the 199
  `\bibitem` keys. The three sets the build cross-checks are identical and
  **no decision remains**. The correction is recorded in `CIT-001`.

## D. Carried from the citation wave

Five records had no authority behind them. A second pass reached three and
corrected them in `fix(citation): confirm the three records a second pass
could reach` (`hermite1858`, `hurwitz1898`, `sierra2009`, each with its
scan named). The two that remain are **A4** and **A5** above.

## E. Rulings of 2026-12-03, and where each one landed

| # | Ruling | What was done |
|---|---|---|
| E1 (A1) | Option (i): correct the caption | The caption of `tab:dimensiones` now reads *“All dimensions stopped expanding, four of them by the four-round cap rather than by the 5 % rule.”* — the four are vacuum selection, methodological, ontological and formative, the ones `saturacion_r2.json` marks `satura: false`. Applied in the text commit of 2026-12-03; `test_saturacion` is unblocked by it. |
| E2 (A2) | State the measured count; hardcoded is fine | The sentence now reads *“…a subsample of each line, 170 of the 924 records of Line 1 (18.4 %) and 417 of the 1,752 of Line 2 (23.8 %)…”*. Feeding the value from the build as a variable is **deferred**: it would pay off when figures or calculations start moving, and the semi-hidden value is itself a candidate for a separate paper. |
| E3 (A3) | Verify the codes, then propose | A subagent validates candidate MSC2020 codes against the official list (donsetch, bladebro where a site walls the fetcher); the proposal with verified official titles goes to the main author in the **closing handoff report** of this merge. |
| E4 (A4) | Keep 2009 — **no extended note needed** (the operator, 2026-12-04: the year is already verified) | The literature already identifies 2009 as the probable first edition; a small survey may confirm it, and the most certain value per best practices wins. The record keeps 2009 with the discrepancy note until that survey says otherwise. |
| E5 (A5) | The standard treatment — **no note added** | No date for a work in preparation; the record keeps its note. No action. |
| E6 (A6) | **Ruled 2026-12-04 and applied**: per-query dates plus re-running the eight with the filter; §3.5 now states it in one clause, and the `falsifiability` term stays in the vocabulary (the criterion is per term and `testability` keeps its own coded evidence). |
| E7 (A7) | **Applied**: the A.2 preamble carries all three dates — 30 October with re-runs on 31 October and 3 November — landed with the proofread. |
| E8 (A8) | Two decimals everywhere | The per-thousand column of `tab:dimensiones` now prints two decimals in every row (`33.20 … 0.60`, `0.15`, `0.20`, and `0.00` for the two zeros). The suite still reports 198 passing, because the assertions parse floats. |
| E9 (A9) | Letter | Kept with the family; no change. |

## How to answer

One line in the **Ruling** cell of each row, referring to the row number.
The rows are applied together, in a single pass over `main.tex` and
`citation.csl.json`, and each application is reported in the merge report
that closes the wave.
