# AUD-003 — Meaning changes the proofread introduced

| id | title | status | date | version |
|---|---|---|---|---|
| AUD-003 | Meaning changes the proofread introduced | open — awaiting the principal author | 2026-12-05 | v0.2.1 |

## 0. Scope and provenance of this report

`AUD-002` established that every difference between the provenance and the
published text is structural, a recorded ruling, or the proofread pass
(`9df6092`), and that the proofread rephrased 105 of the 110 line pairs it
touched. This report is the claim-level review of the pairs that carry a
citation, a table cell or an agent: **62 pairs reviewed, 18 faithful, 31
equivalent, 13 meaning-changed.** The review was produced by a separate pass
that read each pair in its sentence in the provenance file
(`articulo1_planteamiento_v1_en.tex`, sha256 of the received archive
`b75ca7bfa95d9978fc5395586155e8106ecf02b4267b124792b944fb48290967`) and, for
every row whose classification turned on a term or a referent, in the Spanish
original.

Nothing has been edited: the 13 rows are decisions for the principal author.

## 0.0 Disposition of the thirteen rows

| row | disposition | commit |
|---|---|---|
| 88, 148, 224, 225, 447, 546, 547, 559, 567, 582 | **restored to the provenance**, each checked against the Spanish original where a twin exists | `fb93e0a fix(paper): restore the claims the proofread altered` |
| 477 | **kept as the proofread left it**: the caption defines the dash as an empty estimate, the neighbouring row already reads `census`, and the row counts all of OpenAlex — restoring `---` would contradict the table's own legend | — |
| 414 | **applied as option C**: the disputed appositive is dropped — the Spanish and the provenance say "second position" while `tab:dimensiones` lists the dimension first, so the sentence keeps only what both agree on | `bb1ff86` |
| 562 | **applied as option A**: the toy model returns to the agent the Spanish grammar gives it (`…space, which functions as a toy model`) and the count keeps its singular object | `bb1ff86` |

Ten rows are no longer open: this report found them and `fb93e0a` fixed them.
The last two rows were then ruled on by the principal author and applied in
`bb1ff86`: 414 as option C (drop the appositive) and 562 as option A (restore
the provenance). Nothing in this report is open.

## 0.1 Independent verification of the only factual row

Row L582 of the review (the annex numbering of `AUD-002`, which is the
pre-proofread file) reports a changed year. Checked directly:

| source | reads |
|---|---|
| Spanish original, `articulo1_planteamiento_v1.tex` L991 | «prohibido en el estado **desde 1913**» |
| English provenance, `articulo1_planteamiento_v1_en.tex` L639 | «prohibited in the state **since 1913**» |
| `main.tex` L674 (current) | `1909` |
| `grep -c 1909` over the English provenance | **0** |
| `git log -S'1909' -- main.tex` | **`9df6092 fix(paper): apply the proofread of the prose`** |

So the proofread changed a year that both sources state as 1913, and the
change is its own: no other commit touches the number.

## 1. Method and counts

Reviewed 62; FAITHFUL 18, EQUIVALENT 31, MEANING-CHANGED 13.

Material:

- Annex of `docs/reports/20261205_AUD-002_provenance_diff_and_proofread_coverage.md` (110 rows).
- The diff of `9df6092^..9df6092` on `main.tex` (110 removed / 110 added lines), paired hunk-wise; each annex row was zipped positionally with its diff pair and verified by matching the annex "before" cell against the pair's old text (110 of 110 match). The annex line numbers do not coincide with the numbering of the pre-proofread file (offsets from -3 to -99), so contexts were located by distinctive phrases, not by line number.
- Source of record: `es06/articulo1_planteamiento_v1_en.tex` (English provenance). The Spanish original `es06/articulo1_planteamiento_v1.tex` was consulted for every row whose classification turned on a term or a referent (lines 90, 106, 250, 271, 332, 420, 526, 621, 827-828, 872/880, 897, 909, 925, 991 of that file).

Buckets, deduplicated:

- citation-context (old and new line both carry `\cite`, excluding the 5 punctuation-only pairs): 54 rows - 83, 85, 86, 87, 88, 89, 91, 121, 135, 136, 146, 184, 186, 188, 189, 190, 212, 213, 224, 225, 226, 245, 246, 285, 297, 316, 317, 368, 447, 546, 547, 548, 550, 553, 554, 555, 556, 558, 559, 560, 561, 562, 563, 564, 565, 567, 574, 575, 576, 577, 579, 580, 581, 582. This reproduces the count of section 4 of the report and contains all 20 start lines given for that bucket.
- table pairs: 148, 272, 273, 477, 488 (5 rows; no overlap with the citation-context bucket).
- agent pairs: 88, 91, 121, 246, 414, 447, 544, 566, 567, 577, 580, 581 (12 rows; 9 of them also citation-context; 414, 544, 566 are citation-context-free).

Union after deduplication: 62 rows, each read in its sentence in the provenance file and in the post-proofread text.

Classification applied: FAITHFUL - same claim and referents, surface wording only (punctuation, spelling, number style, article, word order, tense); EQUIVALENT - reworded, but what the sentence asserts (agent, objects, quantifiers, modality, attribution) unchanged, including cases where an ambiguous antecedent is resolved to the reading the context already fixes; MEANING-CHANGED - the rephrasing alters the claim: added or removed agent, changed attribution, quantifier or modality, changed subject or object, changed technical term, or a table label naming a different concept.

Cross-checks that decided borderline rows (evidence): the Spanish has `necesidad conceptual` (line 271) where the current reads `logical necessity`; `prohibido en el estado desde 1913` (line 991) where the current reads `1909`; `no describen nada físico conocido` (line 897) where the current reads `no known physical structure`; `AdS/CFT ... que funciona como modelo de juguete` (line 909), where `que` refers to `el espacio anti-de Sitter`, where the current makes AdS/CFT the subject; `matemáticas distintas de las que usa habitualmente` (line 925) where the current reads `other than the kind it habitually uses`; `se escribe un ensamble donde iría un individuo` (line 828) where the current reads `the theory sums over an ensemble where a single geometry would stand`; `desde los principios que plantea esta investigación` (line 86), `se hace desde el paradigma` (line 90), `responde al tipo de problema` (line 332), `La geometría elemental es completa y decidible` (line 880, with `sobre los reales` in line 872), used for rows 83, 86/567, 190 and 555 respectively.

## 2. Meaning-changed rows

| line | provenance | current | what changed |
|---|---|---|---|
| 88 | `\item \emph{Vacuum selection.} If the law of the instrument described above were at work, vacuum selection would assert as existing something for which there is no \emph{a posteriori} evidence, by virtue of the internal structure of the theory: an \emph{a priori} judgment presented as existence.` | `\item \emph{Vacuum selection.} If the law of the instrument described above were at work, the discipline, in vacuum selection, would assert the existence of something for which there is no \emph{a posteriori} evidence, by virtue of the internal structure of the theory: an \emph{a priori} judgment presented as existence.` | the asserting agent changes from the practice `vacuum selection` (Spanish: `La selección de vacío. Afirma como existente...`) to `the discipline`, with the practice demoted to a scope adjunct. |
| 148 | `Epistemology & Connected with metaphysics (pure) & Connected with ontology (adherent)` | `Representation & Connected with metaphysics (pure) & Connected with ontology (adherent)` | the row label of Table `tab:puraadherente` changes from `Epistemology` (Spanish: `Epistemología`) to `Representation`, so the row is now headed by a different concept. |
| 224 | `Bhaskar exempts astronomy from the requirement of experimental closure \cite[p.~33]{bhaskar2008}, but because in astronomy closure obtains by itself; quantum gravity has no such closure and cannot produce it.` | `Bhaskar exempts astronomy from the requirement of experimental closure \cite[p.~33]{bhaskar2008}, but only because in astronomy closure obtains by itself; quantum gravity has no such closure and cannot produce it.` | the added `only` makes closure obtaining by itself the exclusive ground of the exemption, an exclusivity the provenance (and the Spanish `pero porque en ella el cierre se da por sí solo`) does not assert. |
| 225 | `Critical realism has resources with which to answer---the thesis that the world is such that it can be consistently described \cite[p.~200]{bhaskar2008}, the conceptual necessity that reflects natural necessity \cite[pp.~104--119]{harremadden1975}, the objective logical relations of the cultural system (§\ref{sec:realismocritico})---but \emph{A Realist Theory of Science} does not develop them for mathematics.` | `Critical realism has resources with which to answer---the thesis that the world is such that it can be consistently described \cite[p.~200]{bhaskar2008}, the logical necessity that reflects natural necessity \cite[pp.~104--119]{harremadden1975}, the objective logical relations of the cultural system (§\ref{sec:realismocritico})---but \emph{A Realist Theory of Science} does not develop them for mathematics.` | the technical term changes from `conceptual necessity` (Spanish: `la necesidad conceptual que refleja la natural`) to `logical necessity`, so a different kind of necessity is said to reflect natural necessity. |
| 414 | `\paragraph{First level: the discipline discusses its foundations.} The most studied dimension is vacuum selection, which is the subject of the second position: about 880 relevant journal articles.` | `\paragraph{First level: the discipline discusses its foundations.} The most studied dimension is vacuum selection, the first dimension listed in Table~\ref{tab:dimensiones}: about 880 relevant journal articles.` | the appositive identifying vacuum selection changes from its diagnostic role (`the subject of the second position`) to its table order (`the first dimension listed in Table~\ref{tab:dimensiones}`), so the sentence asserts a different fact about it. |
| 447 | `Grouped by journal, the articles of the foundational dimensions---vacuum selection, methodological, representational---are published in the physics journals (\emph{JHEP}, \emph{Physical Review D}, \emph{Classical and Quantum Gravity}), almost always with the terms in a technical sense.`  `[...]` `Critical realism, crossed with physics, quantum, mathematics, or cosmology, gathers 169 works (83 in journals; 8 in the \emph{Journal of Critical Realism}), which touch on quantum mechanics \cite{neocopenhagen2015}; in the indexed literature we found none that deals with string theory or quantum gravity.` | `Grouped by journal, the articles of the physics-side dimensions---vacuum selection, methodological, representational---are published in the physics journals (\emph{JHEP}, \emph{Physical Review D}, \emph{Classical and Quantum Gravity}), almost always with the terms in a technical sense.`  `[...]` `Critical realism, crossed with physics, quantum, mathematics, or cosmology, gathers 169 works (83 in journals), of which 8 are in the \emph{Journal of Critical Realism} and touch on quantum mechanics \cite{neocopenhagen2015}; in the indexed literature we found none that substantively treats string theory or quantum gravity (the single term match is about something else).` | the group label changes from `foundational dimensions` (the term used elsewhere in the paper for a group that includes the ontological dimension) to `physics-side dimensions`, the antecedent of `touch on quantum mechanics` moves from the 169 gathered works to the 8 Journal of Critical Realism works, and `none that deals with` becomes `none that substantively treats` with one off-topic term match disclosed. |
| 477 | `Hilbert--Pólya conjecture (in all of OpenAlex) & 38 & ---` | `Hilbert--Pólya conjecture (in all of OpenAlex) & 38 & census` | the third cell changes from `---` to `census`, so the row now asserts that the 38 is a census count where the provenance stated no counting basis. |
| 546 | `\item \emph{AdS/CFT and GUE.} JT gravity is dual to an average over an ensemble of boundary theories \cite{saad2019}: an ensemble is written where an individual would go.` | `\item \emph{AdS/CFT and GUE.} JT gravity is dual to an average over an ensemble of boundary theories \cite{saad2019}: the theory sums over an ensemble where a single geometry would stand.` | the gloss changes from the agentless `an ensemble is written where an individual would go` to `the theory sums over an ensemble where a single geometry would stand`, adding the theory as agent and replacing the individual the ensemble stands in place of with a single geometry. |
| 547 | `\item \emph{Primes and black holes.} Near a spacelike singularity, Wheeler--DeWitt wavefunctions become automorphic forms whose $L$-functions, expanded as an Euler product, take the form of a primon gas \cite{hartnollyang2025,declerck2025,julia1990}.` | `\item \emph{Primes and black holes.} Near a spacelike singularity, Wheeler--DeWitt wavefunctions become automorphic forms whose $L$-functions, expanded as an Euler product, yield the partition function of a primon gas \cite{hartnollyang2025,declerck2025,julia1990}.` | the object of the claim changes from the primon gas itself (`take the form of a primon gas`) to the primon gas's partition function (`yield the partition function of a primon gas`), with the relation changed from form-identity to yielding. |
| 559 | `There are proved structures that describe nothing physical that is known.` | `There are proved structures that describe no known physical structure.` | the object of `describe` narrows from any known physical thing (`nothing physical that is known`; Spanish: `nada físico conocido`) to physical structures (`no known physical structure`). |
| 562 | `AdS/CFT is formulated in anti-de Sitter space \cite{maldacena1998}, which functions as a toy model: it represents a possible universe and not the observed one (§\ref{sec:modelosjuguete}); the discipline hardly examines it as representation, either of the physical or of the possible, and the model is left without a place in its discourse.` | `AdS/CFT, formulated in anti-de Sitter space \cite{maldacena1998}, functions as a toy model: it represents a possible universe and not the observed one (§\ref{sec:modelosjuguete}); the discipline hardly examines it as representation, either of the physical or of the possible, and the model is left without a place in its discourse.` | the subject of `functions as a toy model` changes from `anti-de Sitter space` (the antecedent of `which`, and of the Spanish `que`) to `AdS/CFT`. |
| 567 | `Made from the paradigm of Section~\ref{sec:paradigma}, the diagnosis shows that the position of the field produces a bias: ...` `[...]` `Although the bias is not absolute, its consequence is the one our hypothesis supposes (§\ref{sec:planteamiento}): a discipline that does not examine the possibilities of representation of its own mathematics with respect to what it represents with it, or those of mathematics different from the mathematics it habitually uses, formulates its problems in the form that its habitual mathematics can solve, which is the law of the instrument \cite[p.~28]{kaplan1964}.` | `Made within the paradigm of Section~\ref{sec:paradigma}, the diagnosis shows that the position of the field produces a bias: ...` `[...]` `Although the bias is not absolute, its consequence is the one our hypothesis supposes (§\ref{sec:planteamiento}): a discipline that does not examine the possibilities of representation of its own mathematics with respect to what the discipline represents with that mathematics, or those of mathematics other than the kind it habitually uses, formulates its problems in the form that its habitual mathematics can solve, which is the law of the instrument \cite[p.~28]{kaplan1964}.` | the class of mathematics the discipline is said not to examine changes from mathematics different from its habitual corpus (`the mathematics it habitually uses`; Spanish: `matemáticas distintas de las que usa habitualmente`) to mathematics other than its habitual kind (`the kind it habitually uses`). |
| 582 | `It was a town in the desert that nobody wanted; in 1931, Nevada legalized gambling, prohibited in the state since 1913 \cite{nevada2016}, and permitting what was taboo elsewhere helped make the region prosperous.` | `It was a town in the desert that nobody wanted; in 1931, Nevada legalized gambling, prohibited in the state since 1909 \cite{nevada2016}, and permitting what was taboo elsewhere helped make the region prosperous.` | the year of the prohibition preceding Nevada's 1931 legalization changes from 1913 to 1909; the Spanish original and the English provenance both read 1913. |

## 3. Table-cell rows

| line | classification | evidence |
|---|---|---|
| 148 | MEANING-CHANGED | row label `Epistemology` -> `Representation`; see section 2. |
| 272 | EQUIVALENT | the trailing `, in Foucault's genealogical reading` is fronted as `, in Foucault's genealogical mode,`; the modifier scope is disambiguated (the reading, not the last list item, is in Foucault's mode) and the content list (counts, sources, Kantian theory, structuralist methodologies) is unchanged. |
| 273 | FAITHFUL | `a lack of object` -> `a lack of an object`: article only; the contrast between a gap and the absence of the object is unchanged. |
| 477 | MEANING-CHANGED | cell `---` -> `census`; see section 2. |
| 488 | FAITHFUL | `06 & Order, lattices` -> `06 & Order, lattices, ordered algebraic structures`: the MSC2020 section 06 label is completed to its official name; same section, same counts (17, 1, ~8, 4-13). |

## 4. Agent rows

| line | classification | evidence |
|---|---|---|
| 88 | MEANING-CHANGED | agent added (`vacuum selection` -> `the discipline`); see section 2. |
| 91 | EQUIVALENT | the sentence is split (`That physics concerns itself mainly with..., responds...` -> `Physics concerns itself mainly with.... This responds...`); `This` refers to the preceding statement, so the taxonomic-need claim and its grounds are unchanged. |
| 121 | EQUIVALENT | `and the problem of vacuum selection` -> `; it then reviews the problem of vacuum selection`: the sequence of the section's steps is made explicit; same agent (the section), same coverage. |
| 246 | EQUIVALENT | `It also has needs` -> `This enterprise also has needs`: pronoun replaced by its antecedent (bringing these tools to theoretical physics); same claim. |
| 414 | MEANING-CHANGED | appositive replaced (diagnostic role -> table position); see section 2. The agreement fix `of how it is tested` -> `of how they are tested` is surface. |
| 447 | MEANING-CHANGED | group label and antecedent changed; see section 2. |
| 544 | EQUIVALENT | `gives 2` -> `gives two` (numeral style); `was excluded for zero precision, because in physics it names a force` -> `was excluded because it had zero precision: in physics it names a force` (same causal chain, the term remains the excluded item); `title and abstract indexed` -> `titles and abstracts indexed` (same scope of the search). |
| 566 | EQUIVALENT | `the field practices unexamined the metaphysics that its empiricist criterion excludes` -> `the field practices the metaphysics that its empiricist criterion excludes without examining it`: the adverb is rewritten as an explicit clause with the same object; agent and claim unchanged. |
| 567 | MEANING-CHANGED | class of mathematics narrowed (corpus -> kind); see section 2. The other changes on the line (`Made from` -> `Made within`; `it ... it` -> `the discipline ... that mathematics`) do not alter the claim. |
| 577 | FAITHFUL | `the worldview of the academy of physics` -> `the worldview of the physics academy`: same agent, noun-phrase order only; a comma is added between the Kaplan and Maslow citations. |
| 580 | EQUIVALENT | `and with the tools of the geometry of his time, which he knew thoroughly, as the manuals ... show` -> `and he used the tools of the geometry of his time, which he knew thoroughly; his manuals ... show it`: Dürer is made the agent of the second action, which the same sentence already attributed to him through the evidence clause; also `opens the question` -> `raises the question` and `tools for empirical verification` -> `tools to empirical verification`, both claim-preserving. |
| 581 | EQUIVALENT | singular generic pronouns become plural (`his technique ... he fixes ... he is` -> `their technique ... they fix ... they are`); `whether it is the formulation itself that limits` -> `... that limits the solutions` makes the implied object explicit; the claim (the formulator fixes which problem is solved, and the formulation may be the limiting factor) is unchanged. |

## 5. Faithful/equivalent rows

| line | class | reason |
|---|---|---|
| 83 | EQUIVALENT | `from the principles` -> `in accordance with the principles`: standpoint preposition replaced by a conformity preposition; the negated assertion (the discipline does not examine toy models in relation to this research's principles) is unchanged. |
| 85 | EQUIVALENT | `hardly approaches` -> `rarely engages with` (same subject `quantum gravity`, same object `the methods`); `in the terms of Döring and Isham` -> `in Döring and Isham's terms` (same attribution); `appear in 17` -> `appear in 17 journal articles` (unit made explicit). |
| 86 | EQUIVALENT | `made from the paradigm` -> `formulated within the paradigm` (Spanish `se hace desde el paradigma`); both assert the hypothesis is grounded in that paradigm. |
| 87 | FAITHFUL | `gives the ground` -> `provides the grounds`: synonym; Bhaskar still supplies the ground for this form. |
| 89 | EQUIVALENT | `problem of the instrument` -> `problem of the law of the instrument` (same referent); `reducing statements about being in terms of statements about knowledge` -> `... to statements about knowledge` (both formulations occur in the quoted Bhaskar sentence); `closing the discourse to a single, institutionally acceptable possible solution` -> `restricting the discourse to a single solution acceptable to the institution` (same confinement claim). |
| 91 | EQUIVALENT | sentence split: `That physics concerns itself mainly with..., responds...` -> `Physics concerns itself mainly with.... This responds...`; `This` refers to the preceding statement, so the claim is unchanged - see section 4. |
| 121 | EQUIVALENT | sequence marker added (`; it then reviews`); same section, same coverage - see section 4. |
| 135 | EQUIVALENT | `is what a number is, in all its possible answers` -> `--a question with many possible answers--is what a number is`: restructure; same claim (the first question raised by the totality is what a number is, and it has many answers). |
| 136 | EQUIVALENT | `includes mathematics, as metaphysics and epistemology` -> `includes mathematics in its aspect as metaphysics and epistemology`: the list reading is removed; the claim (mathematics is included under the metaphysics/epistemology aspect before physical measurement) is unchanged. |
| 146 | EQUIVALENT | object fronting in `we call it pure/adherent representation` -> `The connection with ... we call pure/adherent representation` (same referents); `the branch of the tools` -> `the domain of the tools` plus `precisely`: synonym and intensifier. |
| 184 | FAITHFUL | `the judgment of the third` -> `the judgment of the third position`: ellipsis completed; same diagnostic position. |
| 186 | EQUIVALENT | `that this research addresses` -> `, which this research addresses` (antecedent clarified); `the reach of that restriction` -> `how far that reduction to the minimum reaches` (the restriction is the reduction to the minimum, defined in the previous sentence); `stated` -> `states` (tense; attribution to the 2012 revision unchanged). |
| 188 | EQUIVALENT | `from the interpretational conceptions` -> `among interpretational conceptions of representation`: standpoint preposition and specification; Nguyen's attribution and the content of his argument are unchanged. |
| 189 | FAITHFUL | `examines` -> `examined` (tense) and `analogue` -> `analog` (spelling); no claim. |
| 190 | EQUIVALENT | `responds to the kind of problem` -> `corresponds to the kind of problem` (Spanish `responde al tipo de problema`); both assert the preliminary function is keyed to the kind of problem; a comma and the stranded preposition in `it is worked on` are surface. |
| 212 | FAITHFUL | `dimension` -> `dimensions`: number agreement for the pure and applied pair. |
| 213 | EQUIVALENT | `declares equivalent representations that appear different` -> `declares representations that appear different to be equivalent` (same assertion, restructured); `what it isolates` -> `what overdetermination isolates` (antecedent named, same referent); `what it is that was measured` -> `what was measured` (same claim). |
| 226 | EQUIVALENT | `..., from the neo-Copenhagen reading` is fronted to `Starting from the neo-Copenhagen reading, ...`: the modifier attaches to Mason's discussion instead of to the redefinition; same attribution and content. |
| 245 | EQUIVALENT | `the means by which an era represents change` -> `the means of representation of an era change`: same claim (an era's representational means change). |
| 246 | EQUIVALENT | pronoun replaced by its antecedent - see section 4. |
| 272 | EQUIVALENT | modifier scope clarified - see section 3. |
| 273 | FAITHFUL | article only (`a lack of object` -> `a lack of an object`); same contrast - see section 3. |
| 285 | EQUIVALENT | `, which fix its scope` -> `; these questions fix the scope of the analysis`: antecedent and possessive made explicit; same claim (competency questions fix the analysis's scope). |
| 297 | FAITHFUL | straight quotes replaced by LaTeX `` `` '' quotes in four term names; typography only. |
| 316 | EQUIVALENT | `re-reads a demi-regularity from theories` -> `... in the light of theories`: preposition; the re-reading remains theory-mediated; a comma after `formation` is punctuation. |
| 317 | EQUIVALENT | `the only limit that our hypothesis asserts as a limit` -> `the only thing our hypothesis asserts as a limit`: same claim (the hypothesis posits only the proved separations as limits). |
| 368 | EQUIVALENT | the sample list is made explicit - `20 from $S\wedge U\wedge R$ and its 25 most cited works, and 50 from $S\wedge T$` -> `20 from $S\wedge U\wedge R$; the 25 most cited works of that set; and 50 from $S\wedge T$`: same quantities and sources, the coordination made unambiguous; `the censused strata` -> `strata taken as a census` (same meaning). |
| 488 | FAITHFUL | section label completed to the official MSC2020 name - see section 3. |
| 544 | EQUIVALENT | numeral, causal and number-agreement rewrites - see section 4. |
| 548 | FAITHFUL | fragment completed (`whose coefficients depend` -> `has coefficients that depend`); same claim about the Kerr--Newman family and the golden ratio. |
| 550 | EQUIVALENT | `a relation built from category theory toward physics` -> `a relation built on category theory pointing toward physics`: prepositions; same claim. |
| 553 | FAITHFUL | `Self-reference as a logical limit` -> `Self-reference is a logical limit`: list fragment completed; same claim. |
| 554 | FAITHFUL | `dimension three` -> `dimension 3` (numeral style); `those that relate a bulk to its boundary` -> `the correspondences that relate a bulk to its boundary` (same referent); `the literature reviewed` -> `the reviewed literature` (word order). |
| 555 | EQUIVALENT | `over the reals` added: names the domain of the cited Tarski result (the Spanish states the same qualified claim in line 872); the asserted theorem is unchanged. |
| 556 | FAITHFUL | `about 4` -> `about four`: numeral style. |
| 558 | FAITHFUL | `as our data showed` -> `as our data show`: tense; the finding is unchanged. |
| 560 | EQUIVALENT | `, situated` removed so that `within the contemporary mathematical paradigm` modifies `represent`; `four` -> `4` (numeral style); same claim (the question includes what physics can represent within that paradigm). |
| 561 | EQUIVALENT | `How many of those works ... was not measured` -> `The question of how many ... was not measured`: nominalization, same assertion of non-measurement; a comma separates the two author pairs, matching the two citations. |
| 563 | FAITHFUL | `modular and automorphic forms` -> `automorphic and modular forms` (word order in the pair, same set, same count); `, which appear in 17 articles` -> `; these appear in 17 articles` (same antecedent, same count). |
| 564 | FAITHFUL | `That research is scarce` -> `The scarcity of research`: clause replaced by a noun phrase; same claim. |
| 565 | EQUIVALENT | `the counterpart` -> `the counterparts` (agreement); the Hilbert--Pólya scope is restructured - `in all of OpenAlex only 38 journal articles---866 records of all types---name it in the title or abstract` -> `in all of OpenAlex, 866 records of all types name it in the title or abstract, of which only 38 are journal articles`: same quantities and the same subset relation. |
| 566 | EQUIVALENT | adverb rewritten as an explicit clause - see section 4. |
| 574 | FAITHFUL | `cartesian` -> `Cartesian`: capitalization of the proper adjective. |
| 575 | FAITHFUL | `the third of the things` -> `the third thing` (same referent); a trailing `(§\ref{sec:vacio})` cross-reference is dropped (navigation only, the claim is unchanged). |
| 576 | FAITHFUL | `its zeros` -> `the zeta function's zeros`: pronoun resolved to the same referent (the Euler product is the zeta function's). |
| 577 | FAITHFUL | agent noun-phrase order and citation comma - see section 4. |
| 579 | EQUIVALENT | articles and prepositions (`from title and abstract` -> `from the title and abstract`, `over 21 records` -> `on 21 records`, `over 9 records` -> `on 9 records`); `relevance coincided` -> `the relevance codes coincided`: the compared items are made explicit, the alpha = 1 claim is unchanged. |
| 580 | EQUIVALENT | agent made explicit and idiom rewrites - see section 4. |
| 581 | EQUIVALENT | generic pronouns pluralized and the limiting object made explicit - see section 4. |
