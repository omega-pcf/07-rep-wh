# CIT-002 — Registry verification of the 185 records: the propagation wave's live pass and its 42 findings

| Field | Value |
|---|---|
| **id** | `CIT-002` |
| **title** | Registry verification of the 185 records: the propagation wave's live pass and its 42 findings |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `07-rep-wh` at the wave head of `wave/q7-propagation` |

**Scope.** The findings of ONE live pass of
`scripts/tasks/verify-citations.ts --live` over all 185 records of
`citation.csl.json`, run by the propagation wave that carries the
verification process from `08-sp-clock` to this repository. The report
itemises every row the pass made a FINDING (36 `MISMATCH`, 4
`NO-DOI-CANDIDATE`, 2 `UNRESOLVED`) with the register's own values
quoted, so that the stamped clauses of those rows read
`discrepancy reported (CIT-002)`. No record field was edited by this
wave: the only change to `citation.csl.json` is the embedded clause. The
76 `MATCH` rows carry `fields match` and the 67 `NO-DOI-NEGATIVE` rows
carry `no DOI record (negative title search)`; neither is itemised here.

## Method

- Resolve: a `10.5281`/`10.48550` DOI at DataCite, every other `10.x` DOI
  at Crossref, a record with no DOI to the negative title search (both
  routes are the script's own; one request per 1.1 s, one retry, a 900 s
  runtime budget, every record answered — 0 blocked).
- Compare field by field: `title`, `author` family sequence, `issued`
  year, `container-title`, `volume`/`issue`/`page`, `type` through the
  closed Crossref→CSL map; case and punctuation are representation.
- The `donsetch search` second path over the no-DOI rows was NOT run by
  this wave (the tool is not available in this session); the two
  in-script routes are the ones quoted in the pass's own table, and the
  second path stays open as an open item, without affecting any clause.

## Counts

| Quantity | Value |
|---|---|
| records verified | 185 of 185 |
| records with a DOI | 114 — 76 `MATCH`, 36 `MISMATCH`, 2 `UNRESOLVED` |
| records without a DOI | 71 — 67 `NO-DOI-NEGATIVE`, 4 `NO-DOI-CANDIDATE` |
| `MISMATCH` (finding) | **36** |
| `NO-DOI-CANDIDATE` (finding) | **4** |
| `UNRESOLVED` (finding) | **2** |
| `BLOCKED` | 0 |
| records edited by this wave | 0 — report, never fix |

## The 42 findings, with the register's own values

| key | verdict | authority | finding |
|---|---|---|---|
| `art5` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.21681394 | title: record "Simultaneous identities of the golden ratio and Euler's identity, formally verified in Lean 4 over the known Mersenne prime exponents" vs registry "Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents" (wording differs); author: record "gonzález; garcía; gonzález; dressler" vs registry "gonzález garcía; gonzález garcía; dressler pérez; garcía ordóñez" (names differ) |
| `art6` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.17619486 | author: record "gonzález; garcía; gonzález; dressler" vs registry "gonzález garcía; gonzález garcía; dressler pérez; garcía ordóñez; moreno" (names differ) |
| `art7` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.24815812 | author: record "gonzález; garcía; gonzález; dressler" vs registry "gonzález garcía; gonzález garcía; dressler pérez; garcía ordóñez" (names differ) |
| `art9` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.24772101 | author: record "gonzález; garcía; gonzález; dressler" vs registry "gonzález garcía; gonzález garcía; dressler pérez; garcía ordóñez" (names differ) |
| `ryu2006` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.96.181602 | title: record "Holographic derivation of entanglement entropy from AdS/CFT" vs registry "Holographic Derivation of Entanglement Entropy from the anti–de Sitter Space/Conformal Field Theory Correspondence" (wording differs) |
| `rajan2018` | UNRESOLVED | https://api.crossref.org/works/10.18420/infdh2018-15 | DOI does not resolve in the owning register — finding, never silently repaired |
| `archer1998` | MISMATCH | https://api.crossref.org/works/10.4324/9781315008592 | title: record "Critical Realism: Essential Readings" vs registry "Critical Realism" (one title contains the other (truncation or extension)); issued: record "1998" vs registry "2013 (published-online/issued), 2014 (created)" (no registry year equals the record) |
| `gresle2006` | MISMATCH | https://api.crossref.org/works/10.1080/02564710608530401 | title: record "Foucault’s Las Meninas and art-historical methods" vs registry "Foucault's |
| `bhaskar2008` | MISMATCH | https://api.crossref.org/works/10.4324/9780203090732 | issued: record "2008" vs registry "2013 (published-online/issued), 2014 (created)" (no registry year equals the record) |
| `borger2009` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.0906.3146 | title: record "Λ-rings and the field with one element" vs registry "Lambda-rings and the field with one element" (wording differs) |
| `boecio` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=De%20institutione%20arithmetica&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=De%20institutione%20arithmetica&page[size]=5 | candidate: DataCite 10.11588/diglit.19722 — report, never auto-add |
| `veneziano1968` | MISMATCH | https://api.crossref.org/works/10.1007/BF02824451 | title: record "Construction of a crossing-symmetric, Regge-behaved amplitude for linearly rising trajectories" vs registry "Construction of a crossing-simmetric, Regge-behaved amplitude for linearly rising trajectories" (wording differs) |
| `heydeman2016` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.1605.07639 | title: record "Tensor networks, p-adic fields, and algebraic curves: arithmetic and the AdS₃/CFT₂ correspondence" vs registry "Tensor networks, $p$-adic fields, and algebraic curves: arithmetic and the AdS$_3$/CFT$_2$ correspondence" (wording differs) |
| `maclane1971` | MISMATCH | https://api.crossref.org/works/10.1007/978-1-4612-9839-7 | author: record "mac lane" vs registry "lane" (names differ) |
| `manin2008` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.0809.1564 | title: record "Cyclotomy and analytic geometry over 𝔽₁" vs registry "Cyclotomy and analytic geometry over F_1" (wording differs) |
| `mermin1989` | MISMATCH | https://api.crossref.org/works/10.1063/1.2810963 | author: record "mermin" vs registry "david mermin" (names differ) |
| `vitruvio` | MISMATCH | https://api.crossref.org/works/10.1515/9783111327549 | title: record "De architectura libri decem" vs registry "Vitruvii de architectura libri decem: " (one title contains the other (truncation or extension)) |
| `benioff1976` | MISMATCH | https://api.crossref.org/works/10.1063/1.522953 | title: record "Models of Zermelo Frankel set theory as carriers for the mathematics of physics. I and II" vs registry "Models of Zermelo Frankel set theory as carriers for the mathematics of physics. I" (one title contains the other (truncation or extension)); page: record "618-628 and 629-640" vs registry "618-628" |
| `caramello2017` | MISMATCH | https://api.crossref.org/works/10.1093/oso/9780198758914.001.0001 | title: record "Theories, Sites, Toposes: Relating and Studying Mathematical Theories through Topos-Theoretic “Bridges”" vs registry "Theories, Sites, Toposes" (one title contains the other (truncation or extension)) |
| `murrayvonneumann1936` | MISMATCH | https://api.crossref.org/works/10.2307/1968693 | author: record "murray; von neumann" vs registry "murray; v neumann" (names differ) |
| `holly2001` | MISMATCH | https://api.crossref.org/works/10.1080/00029890.2001.11919803 | title: record "Pictures of ultrametric spaces, the p-adic numbers, and valued fields" vs registry "Pictures of Ultrametric Spaces, the |
| `lyr2026` | MISMATCH | https://api.datacite.org/dois/10.48550/arXiv.2610.31458 | author: record "le yaouanc; richard" vs registry "yaouanc; richard" (names differ) |
| `rs1999` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.83.3370 | title: record "A large mass hierarchy from a small extra dimension" vs registry "Large Mass Hierarchy from a Small Extra Dimension" (one title contains the other (truncation or extension)) |
| `kant1783` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Prolegomena%20zu%20einer%20jeden%20k%C3%BCnftigen%20Metaphysik%2C%20die%20als%20Wissenschaft%20wird%20auftreten%20k%C3%B6nnen&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Prolegomena%20zu%20einer%20jeden%20k%C3%BCnftigen%20Metaphysik%2C%20die%20als%20Wissenschaft%20wird%20auftreten%20k%C3%B6nnen&page[size]=5 | candidate: DataCite 10.3931/e-rara-25000 — report, never auto-add |
| `johnsonpimpinelli2008` | MISMATCH | https://api.crossref.org/works/10.1038/npre.2008.2153.1 | type: record "article" vs registry "journal-article → article-journal" |
| `mackie2012` | MISMATCH | https://api.crossref.org/works/10.46472/cc.01216.0215 | issue: record "1-2" vs registry "0102" |
| `quack2018` | MISMATCH | https://api.crossref.org/works/10.13173/zeitdeutmorggese.168.1.0015 | author: record "quack" vs registry "joachim friedrich quack" (names differ) |
| `boltz2019` | UNRESOLVED | https://api.crossref.org/works/10.34663/9783945561355-05 | DOI does not resolve in the owning register — finding, never silently repaired |
| `frobenius1878` | MISMATCH | https://api.crossref.org/works/10.1515/crll.1878.84.1 | title: record "Über lineare Substitutionen und bilineare Formen" vs registry "Ueber lineare Substitutionen und bilineare Formen." (wording differs) |
| `manin1989` | MISMATCH | https://api.crossref.org/works/10.1016/B978-0-12-218100-9.50017-0 | title: record "Reflections on arithmetical physics" vs registry "REFLECTIONS ON ARITHMETICAL PHYSICS**Dedicated to Alexander Grothendieck on his 60th birthday." (one title contains the other (truncation or extension)) |
| `hauy1784` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Essai%20d'une%20th%C3%A9orie%20sur%20la%20structure%20des%20crystaux%2C%20appliqu%C3%A9e%20%C3%A0%20plusieurs%20genres%20de%20substances%20crystallis%C3%A9es&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Essai%20d'une%20th%C3%A9orie%20sur%20la%20structure%20des%20crystaux%2C%20appliqu%C3%A9e%20%C3%A0%20plusieurs%20genres%20de%20substances%20crystallis%C3%A9es&page[size]=5 | candidate: DataCite 10.3931/e-rara-21886 — report, never auto-add |
| `julia1990` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-75405-0_30 | container-title: record "Number Theory and Physics" vs registry "Springer Proceedings in Physics" (different venue) |
| `aristotelesfisica` | MISMATCH | https://api.crossref.org/works/10.1093/actrade/9780198720683.book.1 | title: record "Physics. Books III and IV" vs registry "Clarendon Aristotle Series: Physics: Books III and IV: Books III and IV" (one title contains the other (truncation or extension)) |
| `newton1672` | MISMATCH | https://api.crossref.org/works/10.1098/rstl.1671.0072 | title: record "A letter of Mr. Isaac Newton … containing his new theory about light and colors" vs registry "A letter of Mr. Isaac Newton, Professor of the Mathematicks in the University of Cambridge; containing his new theory about light and colors: sent by the author to the publisher from Cambridge, Febr. 6. 1671/72; in order to be communicated to the R. Society" (wording differs) |
| `newton1704` | MISMATCH | https://api.crossref.org/works/10.5479/sil.302475.39088000644674 | title: record "Opticks: or, a Treatise of the Reflexions, Refractions, Inflexions and Colours of Light" vs registry "Opticks: or, A treatise of the reflections, refractions, inflexions and colours of light : also two treatises of the species and magnitude of curvilinear figures" (wording differs) |
| `huggettwuthrich` | MISMATCH | https://api.crossref.org/works/10.1093/oso/9780198758501.001.0001 | author: record "huggett; wüthrich" vs registry "wüthrich; huggett" (same names, different order) |
| `domingo2020` | MISMATCH | https://api.crossref.org/works/10.1017/dsd.2020.176 | type: record "paper-conference" vs registry "journal-article → article-journal" |
| `bushnell2013` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Using%20a%20%E2%80%98dark%20horse%E2%80%99%20prototype%20to%20manage%20innovative%20teams&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Using%20a%20%E2%80%98dark%20horse%E2%80%99%20prototype%20to%20manage%20innovative%20teams&page[size]=5 | candidate: DataCite 10.13140/2.1.2361.7602 — report, never auto-add |
| `thompsonklein2017` | MISMATCH | https://api.crossref.org/works/10.1007/978-981-10-7524-7_4 | author: record "thompson klein" vs registry "klein" (names differ); container-title: record "Creativity, Design Thinking and Interdisciplinarity" vs registry "Creativity in the Twenty First Century" (different venue) |
| `vial2017` | MISMATCH | https://api.crossref.org/works/10.1007/978-981-10-7524-7_9 | container-title: record "Creativity, Design Thinking and Interdisciplinarity" vs registry "Creativity in the Twenty First Century" (different venue) |
| `muratovski2017` | MISMATCH | https://api.crossref.org/works/10.1007/978-981-10-7524-7_1 | container-title: record "Creativity, Design Thinking and Interdisciplinarity" vs registry "Creativity in the Twenty First Century" (different venue) |
| `taylorzhu2024` | MISMATCH | https://api.crossref.org/works/10.1103/PhysRevLett.132.221602 | title: record "w₁₊∞ algebra with a cosmological constant and the celestial sphere" vs registry "<mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" display="inline"><mml:mrow><mml:msub><mml:mi mathvariant="normal">w</mml:mi><mml:mrow><mml:mn>1</mml:mn><mml:mo>+</mml:mo><mml:mi>∞</mml:mi></mml:mrow></mml:msub></mml:mrow></mml:math> |

The rows are classified as the pass classified them, and none of them is
repaired here: the record stays exactly as cited, and the fix — if the
author rules on one — is a separate, explicit act. The two `UNRESOLVED`
rows are identifiers that do not resolve in their own register, which
the process treats as a material difference in its own right.

## Disposition

- The 42 findings are stamped `Registry check: <Authority>, 2026-12-20;
  discrepancy reported (CIT-002).`; the 76 matches carry `fields match`
  and the 67 negative rows `no DOI record (negative title search)`;
  `pnpm run csl:verify` re-checks every clause offline.
- Open: the `donsetch search` second path over the 71 no-DOI rows; the
  author's rulings on the 42 findings — an unresolvable DOI is never
  repaired by a wave, and neither is a record whose title, author, year,
  venue or `type` the register disagrees with, nor a DOI candidate that
  is added only by his call.

---

## Related documents

- `docs/citations.md` §4 step 1 — the process this pass executes, named
  family-wide.
- `08-sp-clock` `docs/reports/20261220_CIT-002_61_record_registry_verification.md`
  — the first application of the process.


---

## Addendum (2026-12-21) — MATERIAL fixes applied

Applied on branch `wave/cit-material` under the operator's ruling on the
triage `CIT_TRIAGE_20261221`: every MATERIAL row of that triage is applied,
the `type` rows included at the triage's medium confidence, one rejection
noted below. The rows of this report stay untouched as the snapshot of the
pass; this section records the settlement.

| key | field | before | after | authority |
|---|---|---|---|---|
| `art5` | title | `Simultaneous identities of the golden ratio and Euler's identity, formally verified in Lean 4 over the known Mersenne prime exponents` | `Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents` | DataCite 10.5281/zenodo.21681394 + `04-mersenne-cr` `package.json` description |
| `art5` | author | González, J.; García, L.; González, V.; Dressler, I. (split surnames, reordered) | González García, Jorge Armando; González García, Víctor Manuel; Dressler Pérez, Itzel Marion; García Ordóñez, Luz María | DataCite 10.5281/zenodo.21681394 |
| `art6` | author | same four split surnames | same four compound surnames, deposit order | DataCite 10.5281/zenodo.17619486 |
| `art7` | author | same four split surnames | same four compound surnames, deposit order | DataCite 10.5281/zenodo.24815812 |
| `art9` | author | same four split surnames | same four compound surnames, deposit order | DataCite 10.5281/zenodo.24772101 |
| `thompsonklein2017` | author | family `Thompson Klein`, given `J.` | family `Klein`, given `Julie Thompson` | Crossref 10.1007/978-981-10-7524-7_4 (medium) |

**Operator rejection applied:** the triage's `art6` row also proposed adding the
deposit's fifth creator `Moreno, M.`; the operator ruled that Moreno, M. belongs
only to article `01` of this repository's set and is **not** part of the others,
so that part of the finding is dropped and `art6` carries the same four compound
creators as `art5`, `art7` and `art9`. The compound-surname corrections
themselves stand and are applied. Nothing else in `07` was touched — in
particular `scripts/shared-files.json` and `scripts/tasks/witness-inventory.ts`
carry another session's in-flight work and were left alone and unstaged.

Derived artifacts were regenerated with `pnpm run metadata`
(`src/bibliography.bib` and `CITATION.cff` follow the records; `.zenodo.json`
moves only in the reference and related-identifier lines these records drive
and is byte-identical across regeneration runs). Gates after the edit:
`csl:check`, `csl:verify`, `selfcitations:check`, `preprint-notes:check`
(where the repository carries it), `type-check`, `test:build` and the full
`validate`. Nothing was pushed; the work is a local `--no-ff` merge of
`wave/cit-material`.
