# PRF-001 — Proofread of the manuscript prose

| Field | Value |
|---|---|
| ID | PRF-001 |
| Title | Proofread of the manuscript prose |
| Status | Report — findings only, nothing edited |
| Date | 2026-12-03 |
| Version | 1.0 |

## Scope

The whole running prose of `main.tex` was read: the abstract and keywords, sections 1–7, the table captions and footnotes, and the appendix's prose. Deliberately skipped: the bibliography entries, the query filter strings, and the 277 lines of appendix table data. No file was edited — the prose belongs to the author, so this round only reports findings.

Seven proofreaders covered disjoint line ranges (68–160, 161–256, 257–383, 384–500, 501–580, 581–673, 674–978) and each returned numbered findings, a count by category, and a statement of what was checked and found clean. This report consolidates them: **167 findings in total**, numbered 1–167 continuously in line order.

## Summary

**Count by category**

| Category | Findings |
|---|---:|
| typo | 3 |
| grammar | 45 |
| punctuation | 13 |
| terminology | 28 |
| clarity | 65 |
| claim | 13 |
| **Total** | **167** |

**Count by section**

| Section | Lines | typo | grammar | punctuation | terminology | clarity | claim | Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Abstract and introduction | 68–160 | 0 | 9 | 4 | 2 | 8 | 3 | 26 |
| Research paradigm | 161–256 | 0 | 7 | 2 | 5 | 10 | 0 | 24 |
| Methods | 257–383 | 0 | 3 | 2 | 6 | 7 | 1 | 19 |
| Results I — the three levels of Line 1 | 384–500 | 1 | 4 | 1 | 5 | 9 | 4 | 24 |
| Results II — Line 2 | 501–580 | 0 | 6 | 0 | 5 | 10 | 0 | 21 |
| Discussion and conclusions | 581–673 | 2 | 12 | 4 | 4 | 17 | 3 | 42 |
| Appendix | 674–978 | 0 | 4 | 0 | 1 | 4 | 2 | 11 |
| **Total** | 68–978 | 3 | 45 | 13 | 28 | 65 | 13 | **167** |

## Outcome of the pass (2026-12-04)

**160 of the 167 findings were applied** to `main.tex` in
`fix(paper): apply the proofread of the prose`, together with twelve test
anchors that parse the sentences those corrections rephrased — no
assertion was weakened. Two needed no edit because their premise was
absent (#74: no spaced `%` remains in the file; #157: “the extensive
part” is a defined term of the manuscript). Five were left for the
author:

| # | Line | Why it was left | Disposition |
|---|---|---|---|
| 4 | 90 | the report read one figure twice: the `17` of L90 is the **census** of Table 2's row, the `about 17` of L88 is the **strata estimate** of Table 1 (CI 5–53) — different quantities | closed by verification; the only thing worth doing is optional clarity, marking the census as counted rather than estimated |
| 47, 61 | 242, 319 | converting two `Section~\ref` to `§` would break the manuscript's own convention: all eight top-level section references are spelled out and `§` is reserved for subsections | closed — the report's premise failed |
| 149 | 661 | naming the ten-record sample would invent data the manuscript does not document | **applied 2026-12-04** (ruling: clarity) — the sentence now names both referents: the second coder re-coded 10 records and agreed on 9, and the 8 title-only records are 13 technical of the 50-record sample |
| 165 | 944 | verified against the cited source: the round's definition file says *“clases de tres caracteres”* and the class component (11M, 18B) is three characters; the five-character codes of the appendix are subclasses | closed — correct as written |

## Findings that touch a figure or a count (13 claim-level findings)

These are the ones a reader can check directly against the data; they come first because they are the cheapest to verify.

- **#4 · L90** — "appear in 17" — The same figure is given exactly here ("17") and hedged there ("about 17"); one of the two is wrong. → Standardise the hedge (both "about 17" if from coded samples, both "17" if exact).
- **#19 · L124** — "a single argument, in seven steps" — The enumeration yields six moves (begins, continues, then presents, reviews, then gathers, ends); only by splitting the fourth sentence's two subsections does it reach seven. → Mark the steps explicitly or split "toy models … and vacuum selection" into two steps.
- **#26 · L155** — "Epistemology" — The column header does not describe its cells; row values are representation types, not epistemology. → Header "Representation" (or "Kind of representation").
- **#64 · L348** — "the general ones (00, 01, 97)" — In MSC2020 (verified against the official AMS classification) 00 is "General and overarching topics", 01 is "History and biography", 97 is "Mathematics education" — only 00 is general. The arithmetic itself is correct (see clean checks). → "all except 00, 01, and 97 (general, history, and education)".
- **#78 · L427** — "the second doubles" — The metaphysical series is **×2.3** (L441: 5.9 → 13.5). → "the second grows by ×2.3" / "more than doubles".
- **#79 · L434** — "6,601 … 7,562 … 6,956" — These sum to 21,119, but the base corpus is 26,546 (L392, L449); no pre-2000/undated period is shown or acknowledged. → Add a note ("articles before 2000 not shown") or reconcile the totals.
- **#80 · L449** — "ranges from 44% … to 30%" — The enumeration then drops to 28%, 18% and 17%, so 30% is not the lower bound. → "ranges from 44% in vacuum selection down to 17% in the ontological dimension", with the rest listed after.
- **#86 · L451** — "we found none that deals with string theory" — Table 1 (L409) reports **1** record with critical-realism terms in the string-theory corpus, and L389 admits "the two records that contain those terms". → Qualify: "none that substantively treats string theory or quantum gravity (the single term match is about something else)".
- **#128 · L614** — "38 journal articles---866 records of all types" — The verb *name* attaches to "38 journal articles", but the dash-aside implies the 866 name it (38 being the journal subset); the two numbers sit in apposition to different scopes, and 38/866 ≈ 4% journal share looks anomalous against the base corpus (L661). → "866 records of all types name it in the title or abstract, of which only 38 are journal articles" (verify both figures).
- **#149 · L661** — "agreed on 9 of 10 records" — If "the sample" is the cross-query sample, 13 > 10 is impossible; if it is another sample, the referent must be named. → Specify ("in the full sample…") or reconcile the numbers.
- **#155 · L672** — "prohibited in the state since 1913" — The standard account is that Nevada banned gambling in **1909** and re-legalized it on March 19, 1931 (the 1931 in the sentence checks out); 1913 appears in sources describing laws that *loosened* or licensed social games, or as an (uncommon) ban date. → Verify against `nevada2016`; most likely "since 1909".
- **#165 · L944** — "the names of their three-character classes" — No three-character code appears next to it; the class codes in the same appendix are five characters (e.g. **11M06** at L847, **18B25** at L885). → Verify against the definition file and rewrite (e.g. "their class codes such as 11M06" or "their lettered classes such as 11M").
- **#167 · L948** — "of October 30, 2026" — The section dates all queries to one day while two rows carry later dates. → If 30 October is only the main batch, say so ("of 30 October 2026, with re-runs on 31 October and 3 November 2026"); else widen the date range.

## All findings (1–167, in line order)

Columns: line number in `main.tex`, the quoted words (≤10 as reported by the worker), the category, what is wrong, and the suggested correction. Workers' wording is kept, tightened to one or two sentences per cell.

| # | Line | Quote | Category | What is wrong | Suggested correction |
|---:|---:|---|---|---|---|
| 1 | 86 | "examines them in themselves from the principles" | clarity | "examines … from the principles" doesn't parse on first reading (the counts after the colon measure "examines in themselves", not "from principles"). | "the discipline rarely examines them in themselves, in accordance with the principles this research sets out". |
| 2 | 88 | "adequately represents what it represents" | clarity | "it" is ambiguous (mathematics or physics), and the sentence first separates three things but the dash appositive names only two ("the intransitive object from the transitive one"). | "whether the mathematics of physics adequately represents the objects it is meant to represent — the intransitive object, of which what is known and what we know how to represent are the transitive aspects". |
| 3 | 90 | "appear in 17" | grammar | Missing noun; the parallel earlier says "articles". | "appear in 17 journal articles". |
| 4 | 90 | "appear in 17" | claim | The same figure is given exactly here ("17") and hedged there ("about 17"); one of the two is wrong. | Standardise the hedge (both "about 17" if from coded samples, both "17" if exact). |
| 5 | 90 | "in the terms of Döring" | grammar | Non-idiomatic prepositional phrase. | "in Döring and Isham's terms". |
| 6 | 90 | "hardly approaches the methods" | clarity | Reads as "almost reaches" rather than "rarely uses". | "quantum gravity rarely engages with the methods". |
| 7 | 94 | "hypothesis is made from the paradigm" | grammar | "made from" is the wrong collocation. | "Our hypothesis is formulated within the paradigm set out in Section…". |
| 8 | 96 | "gives the ground for this form" | grammar | Unnatural collocation. | "Bhaskar provides the grounds for this form". |
| 9 | 100 | "a non-empirical knowledge of it" | grammar | Article before mass noun. | "the possibility of non-empirical knowledge of it". |
| 10 | 100 | "vacuum selection would assert as existing" | clarity | A practice ("vacuum selection") is made the agent of "assert", and the next "It would reduce being to not knowing" has no clear referent. | "the discipline, in vacuum selection, would assert the existence of something for which…" and "This would reduce being to not knowing." |
| 11 | 103 | "of the instrument it would be hidden" | punctuation | Missing comma after an introductory *if*-clause (L100 has it). | "…were a problem of the instrument, it would be hidden…". |
| 12 | 103 | "a problem of the instrument" | terminology | Established term is "law of the instrument" (L72, 86, 99, 100, 107). | "a problem of the law of the instrument" (or "an instrument problem"). |
| 13 | 103 | "being in terms of statements about knowledge" | grammar | Conflates "reduce to" with "analyse in terms of" (cf. L94 "reduced to or analysed in terms of"). | "reducing statements about being to statements about knowledge". |
| 14 | 103 | "closing the discourse to a single" | grammar | "closed to X" means X is excluded, the opposite of the intended "only one solution allowed"; "institutionally acceptable possible" also stacks oddly. | "while restricting the discourse to a single solution acceptable to the institution". |
| 15 | 103 | "One error on three planes" | terminology | The same triad is named two ways one paragraph apart. | Use one term ("three planes" or "three forms") for both. |
| 16 | 105 | "in this way it does not avoid it" | punctuation | Missing comma after the introductory participial phrase. | "by excluding metaphysics in this way, it does not avoid it…". |
| 17 | 107 | "responds in large part to a taxonomic need" | clarity | The long "That …"-clause subject reads as a finished statement at first reading; verb arrives far from its subject. | Split: "Physics concerns itself mainly with what exists and can be tested, and not with metaphysics, epistemology, or representation. This responds in large part to a taxonomic need…" |
| 18 | 111 | "we turned to the tools" | grammar | (tense) — past and present flip mid-paragraph. | Make both past ("we … used them for two purposes") or both present ("we turn to the tools … We use them"). |
| 19 | 124 | "a single argument, in seven steps" | claim | The enumeration yields six moves (begins, continues, then presents, reviews, then gathers, ends); only by splitting the fourth sentence's two subsections does it reach seven. | Mark the steps explicitly or split "toy models … and vacuum selection" into two steps. |
| 20 | 138 | "and magnitude, which is continuous" | punctuation | The second Latin gloss opens with `---` but never closes before "; he assigns", leaving an unbalanced em-dash while the main clause continues (the first gloss is properly paired). | Close the pair: "…continuous---``continua et suis partibus iuncta''---; he assigns", or set both glosses off with commas. |
| 21 | 138 | "what a number is, in all its possible answers" | clarity | Dangling modifier: "its" has no clear antecedent (the question? the totality?). | "The first question this totality raises — a question with many possible answers — is what a number is." |
| 22 | 140 | "includes mathematics, as metaphysics and epistemology" | clarity | "as" reads as "together with", which is impossible (metaphysics cannot include itself). | "It therefore includes mathematics in its aspect as metaphysics and epistemology, before…" |
| 23 | 149 | "Connected with metaphysics … we call it" | grammar | Dangling participle (we are not what is connected); repeats for "Connected with ontology … we call it adherent representation". | "The connection with metaphysics …, we call pure representation" / "The connection with ontology, with the physical, we call adherent representation". |
| 24 | 149 | "it is the branch of the tools" | clarity | "branch" used twice with different senses; "the branch of the tools with which physics describes the physical" is not parseable on first reading. | "although it is precisely the domain of the tools with which physics describes the physical". |
| 25 | 152 | "and what validates each" | punctuation | Caption has a double "and" ("X and Y, and Z"). | "Pure representation, adherent representation, and what validates each." |
| 26 | 155 | "Epistemology" | claim | The column header does not describe its cells; row values are representation types, not epistemology. | Header "Representation" (or "Kind of representation"). |
| 27 | 184 | "what must be true at once of the world" | clarity | "at once" is read first as "immediately" rather than "simultaneously". | Set it off — "what must be true, at once, of the world, of mathematics, and of logic". |
| 28 | 190 | "the judgment of the third" | grammar | Breaks parallel with "the judgment of the first position" (two lines earlier); "position" is the technical term of the three-position scheme. | "the judgment of the third position". |
| 29 | 194 | "exists---representation---that same problem---and metatheoretical structuralism" | clarity | Two dash-pairs (one inside the other) in one sentence; the apposition interrupts the list and the sentence is hard to parse on first reading. | Use commas/parentheses for the apposition, e.g. "…, representation (that same problem), and metatheoretical structuralism". |
| 30 | 198 | "stated, in its 2012 revision" | grammar | (tense) — past "stated" is semicolon-joined to present "the 2025 revision includes"; the two halves are parallel statements about what entries say. | "states, in its 2012 revision … the 2025 revision includes". |
| 31 | 198 | "the metaphysical that this research addresses" | clarity | The relative clause attaches on first reading to the last item of the list, not to "the intersection". | "…, and the metaphysical, which this research addresses (Figure…)". |
| 32 | 198 | "shows the reach of that restriction" | clarity | "that restriction" has no antecedent in the paragraph (nothing is called a restriction; the candidates are the reduction "to the minimum" and the pre-test condition named two sentences earlier). | Name it, e.g. "shows how far that reduction to the minimum reaches". |
| 33 | 200 | "Galilean, minimalist, and multiple-models" | terminology | Hyphenated compound stands alone as a noun in a list of kinds, where the siblings are unhyphenated. | "multiple models" (keep the hyphen only if it is retained as a fixed label, e.g. "multiple-models idealization"). |
| 34 | 202 | "from the interpretational conceptions, Nguyen argues" | grammar | "from" + definite plural gives no valid source for "argues"; reads as a mis-set preposition. | "Among interpretational conceptions of representation, Nguyen argues …". |
| 35 | 204 | "an analogue system" | terminology | British "analogue" in an otherwise US-spelling text ("modeling", "idealized", "organize", "recognizing"), and "neighboring" appears in the same sentence. | "an analog system". |
| 36 | 204 | "Hartmann studied models as tools" | grammar | (tense) — past "studied" coordinated with present "Luczak examines how toy models are talked about" for two completed publications. | "…, and Luczak examined how toy models are talked about". |
| 37 | 206 | "responds to the kind of problem" | clarity | On first reading it is unclear what the "function" responds to; the intended sense is correspondence with the problem type. | "corresponds to the kind of problem". |
| 38 | 206 | "In a wicked problem that order" | punctuation | Without a comma, "problem that order does not hold" momentarily parses as a relative clause. | "In a wicked problem, that order does not hold". |
| 39 | 206 | "the representations with which it is worked on" | grammar | "with which" already carries the preposition; the stranded "on" is redundant. | "the representations with which it is worked". |
| 40 | 215 | "the pure and the applied dimension" | terminology | Singular here, then "the two dimensions" later in the same paragraph; the pair needs the plural. | "between the pure and the applied dimensions of the theory of knowledge". |
| 41 | 219 | "declares equivalent representations that appear different" | clarity | Attributive "equivalent" makes the noun phrase self-contradictory on first reading ("equivalent representations that appear different"). | "which declares representations that appear different to be equivalent". |
| 42 | 219 | "what it isolates is a structure" | clarity | "it" should be overdetermination, but "experimental closure" is the nearer antecedent, so the first reading goes to the wrong sentence subject. | "but what overdetermination isolates is a structure". |
| 43 | 227 | "but because in astronomy closure obtains by itself" | grammar | The "but because" clause has no main verb before the semicolon; the sentence breaks mid-construction. | "but only because in astronomy closure obtains by itself; quantum gravity …". |
| 44 | 229 | "the conceptual necessity that reflects natural necessity" | terminology | The same Bhaskarian notion contrasted with natural necessity is called "logical necessity" at L164 ("the logical necessity that Bhaskar separates"). | Pick one name and use it in both places (or state why they differ). |
| 45 | 229 | "The knot is more precise" | clarity | "The knot" has no antecedent anywhere in lines 161–256; if it is defined before line 161, disregard, otherwise introduce it at first use in this section. | First mention should name it, e.g. "The knot identified in §planteamiento …". |
| 46 | 236 | "forces a redefinition of realism, from the neo-Copenhagen reading" | grammar | Dangling modifier: the "from" phrase trails the clause it should introduce. | "Starting from the neo-Copenhagen reading, Mason discusses whether …". |
| 47 | 242 | "Section~\ref{sec:resultados}" | terminology | The only cross-reference in the range spelled out; the other 27 in-range references use "§"/"§§". | "§\ref{sec:resultados}" (unless this one reference is deliberately outside the § convention — then apply that convention uniformly). |
| 48 | 246 | "domains; in particular, the Foucauldian project" | punctuation | Semicolon joins an independent clause to a verbless apposition. | Colon (or comma): "… in other domains: in particular, the Foucauldian project of interrogating …". |
| 49 | 250 | "the means by which an era represents change" | clarity | Garden path: "represents change" first reads as "represents [something]", and only at the final word does "change" become the verb. | "studies how the means of representation of an era change" (or "…how the means by which an era represents itself change"). |
| 50 | 254 | "It also has needs different from those" | clarity | "It" has no clear antecedent (the previous sentence's subject is a gerund phrase, "bringing these tools …"; a development having "needs" does not read naturally). | "This enterprise also has needs …" or repeat the subject explicitly. |
| 51 | 264 | "would force the law of the instrument" | clarity | Transitive *force* has no natural complement here; the reader stalls before *because*. | "would impose the law of the instrument" (or "force the law of the instrument onto the discipline"). |
| 52 | 275 | "methodologies, in Foucault's genealogical reading" | clarity | The trailing phrase is stranded after a long list, so it attaches to "the structuralist methodologies" instead of to "A reading of …". | Move it to the head: "A reading, in Foucault's genealogical mode, of the counts and the sources from …". |
| 53 | 276 | "a gap and not a lack of object" | grammar | Missing article. | "a gap and not a lack of an object" (or "the lack of an object"). |
| 54 | 288 | "collected, which fix its scope" | clarity | *Which* has two candidate antecedents (the questions / the data), and *its* is ambiguous. | "…, written before the data are collected; these questions fix the scope of the analysis." |
| 55 | 296 | "and what is represented as part of" | clarity | "as part of the problem of unification" can attach to "what is represented" rather than to the relation. | "a systematic absence, as part of the problem of unification, of the relation between …". |
| 56 | 301 | "the relation between representation and the represented" | terminology | The same relatum as RQ1 (line 296), which says "mathematical representation" and "what is represented". Two names for one relation. | Adopt one wording across RQ1/CQ1 (RQ1's, or "the represented" everywhere). |
| 57 | 307 | "string theory" | punctuation | Straight `"` in LaTeX renders as a closing quote (”) on *both* sides in OT1 and T1; the document itself uses ``…'' correctly at line 360. Recurs at line 311 (four terms) and line 346 (five terms). | ``string theory'', ``quantum gravity'', etc. (Caveat: I could not check whether the preamble redefines `"`, as that is outside my assigned range.) |
| 58 | 308 | "epistemological, representational, and formative" | terminology | This Line-1 dimension list has seven dimensions; line 359 lists eight, ending "formative and institutional". *Institutional* is missing here (order also differs from 359). | Add "institutional" and align the two lists. |
| 59 | 319 | "abduction re-reads a demi-regularity from theories" | grammar | Preposition reads wrong; the table at line 275 defines the same move as re-reading "in the light of theories". | "…, in the light of theories" (or "through theories"). |
| 60 | 319 | "To move from cause to formation we rely" | punctuation | Missing comma after the introductory infinitive phrase. | "To move from cause to formation, we rely … on Al-Amoudi". |
| 61 | 319 | "Section~\ref{sec:paradigma}" | terminology | The only cross-reference in the range written out as "Section"; every other one (264, 266, 273–277, 308, 313, 319 first half, 321, 323, 325, 347, 353) uses §. | `§\ref{sec:paradigma}`. |
| 62 | 325 | "the only limit that our hypothesis asserts" | clarity | Plural "they" plus "limit … asserts as a limit" makes the sentence stall on first reading. | "the only thing our hypothesis asserts as a limit" (or "the only limits our hypothesis asserts"). |
| 63 | 346 | "works with" | terminology | $S$ is given two different extensions: the two-term corpus at line 310 (Line 1) and this five-term corpus (Line 2); lines 346 and 371 then use $S$ in the Line-2 sense. | A distinct symbol for Line 2 (e.g. S₂) or an explicit note that $S$ is redefined per line. |
| 64 | 348 | "the general ones (00, 01, 97)" | claim | In MSC2020 (verified against the official AMS classification) 00 is "General and overarching topics", 01 is "History and biography", 97 is "Mathematics education" — only 00 is general. The arithmetic itself is correct (see clean checks). | "all except 00, 01, and 97 (general, history, and education)". |
| 65 | 349 | "The degree of reading of each source" | clarity | "Degree of reading" is opaque on first pass. | "The extent to which each source was read is declared in the verification table." |
| 66 | 371 | "20 from $S\wedge U\wedge R$ and its 25 most cited works" | clarity | Unclear whether "20" distributes over both or whether the 25 most-cited works are taken whole. | "in addition, 20 from $S\wedge U\wedge R$; the 25 most cited works of that set; and 50 from $S\wedge T$." |
| 67 | 371 | "for the censused strata" | terminology | Nonstandard coinage; line 371 itself uses the noun "a census" two sentences earlier. | "strata taken as a census" (or "fully counted strata"). |
| 68 | 373 | "treats the relation between mathematics and physics as a problem" | grammar | The $S\wedge U\wedge R$ class list mixes verb phrases ("treats the relation…", "treats it partially") with noun labels ("technical", "speculative framework"), unlike the label-plus-definition pattern used for Line 1 in the same paragraph. | "as full treatment (treats the relation … as a problem), partial treatment, technical (term mentioned in passing), or speculative framework." |
| 69 | 373 | "the classes of Line~1 were used" | terminology | The same set is "categories" in this paragraph's heading, in line 353 ("The categories and their application"), and in line 286; "class" also denotes MSC2020 classes at line 348, compounding the ambiguity. | Use "categories" consistently. |
| 70 | 389 | "the final definitions of each dimension" | grammar | The participle *counted* attaches to "definitions", which cannot be counted in journal articles; the terms/queries are what is counted. | "the terms of each dimension as finally defined …, counted in journal articles and in all records". |
| 71 | 389 | "from the philosophy, history, and sociology" | clarity | (low): preposition reads wrong; a discipline is not discussed "from" its philosophy/history/sociology. Recurs at L423 (and L451 "discusses the question from non-empirical theory assessment, …"). | "from within the philosophy, history, and sociology of the discipline" or "in". |
| 72 | 389 | "blind-coded samples" | terminology | Four forms in one section — L392/L460 "blind coding", L457 "coded blind", L493 "blind samples". | Standardise, e.g. "blind coding" for the method, "samples coded blind" for the samples. |
| 73 | 392 | "treat each dimension as their subject" | grammar | *each … their* number clash; "their" binds ambiguously to "each dimension". | "as its subject" (or "as the subject of the article"). |
| 74 | 392 | "the 5 % rule" | punctuation | Stray space before `%` (the same caption has tight `95%`; this is the only spaced `%` in the file). | `5\%`. |
| 75 | 421 | "the subject of the second position" | clarity | "second position" is unexplained and clashes with the same sentence calling it "the most studied" (~880); it is the first dimension row of the table. | Name it ("the first dimension listed in Table 1", or whatever ranking is meant). |
| 76 | 421 | "of how it is tested" | clarity | Pronoun *it* has no clear singular antecedent (them = foundations, plural). | "of how they are tested" or "of how such claims are tested". |
| 77 | 425 | "speculative frameworks: about 4 relevant works" | clarity | The colon makes the extrapolated ~4 look like an apposition to the five *irrelevant* items (2+3+10+5 = 20; ~4 = 2/20 × 38). | Separate: "… frameworks. Scaling up, about 4 relevant works in journals." |
| 78 | 427 | "the second doubles" | claim | The metaphysical series is **×2.3** (L441: 5.9 → 13.5). | "the second grows by ×2.3" / "more than doubles". |
| 79 | 434 | "6,601 … 7,562 … 6,956" | claim | These sum to 21,119, but the base corpus is 26,546 (L392, L449); no pre-2000/undated period is shown or acknowledged. | Add a note ("articles before 2000 not shown") or reconcile the totals. |
| 80 | 449 | "ranges from 44% … to 30%" | claim | The enumeration then drops to 28%, 18% and 17%, so 30% is not the lower bound. | "ranges from 44% in vacuum selection down to 17% in the ontological dimension", with the rest listed after. |
| 81 | 449 | "reaches the journals less than what is written" | clarity | Comparative lacks its verb in the second clause; hard on first reading. | "reaches the journals less often than work in the field as a whole". |
| 82 | 449 | "a quarter of the sample are speculative" | clarity | *the sample* has no antecedent in this paragraph (it is the n=20 sample of L425). | "a quarter of that sample of 20". |
| 83 | 451 | "the first are Foundations of Physics" | grammar | Noun missing after *the first* (and the ontological sentence carries counts, this one does not). | "the first journals are …" / "the leading journals are …". |
| 84 | 451 | "the foundational dimensions---vacuum selection, methodological, representational" | terminology | *foundational* means level 1 elsewhere (L421, L427: ontological, methodological, vacuum), yet here it includes level 3's *representational* and omits the ontological. | Rename the group (e.g. "the physics-side dimensions") or restrict to level 1. |
| 85 | 451 | "which touch on quantum mechanics" | clarity | *which* can attach to 169 works, 83 in journals, or the 8 in the *Journal of Critical Realism*. | State the antecedent ("of these, … touch on"). |
| 86 | 451 | "we found none that deals with string theory" | claim | Table 1 (L409) reports **1** record with critical-realism terms in the string-theory corpus, and L389 admits "the two records that contain those terms". | Qualify: "none that substantively treats string theory or quantum gravity (the single term match is about something else)". |
| 87 | 453 | "For zero precision in their sample" | clarity | *their* points back to the three stemming terms (relationism etc.), which are not the terms excluded in this sentence. | "for zero precision in the samples of those terms". |
| 88 | 457 | "the procedure of the line" | terminology | Lowercase, unnumbered; the paper writes *Line~1 / Line~2* everywhere else. | "the procedure of Line 2". |
| 89 | 457 | "agreement on the class" | clarity | (low): reads as a missing word (*the class* of what). | "agreement on the relevance class" (α=0.75). |
| 90 | 460 | "Base corpus S in journals: 58,996" | terminology | "base corpus" with 26,546 journal articles is at L392/L449; the two labels collide (and outside this range the appendix also labels Line 1's corpus "Base corpus $S$"). | Distinguish explicitly, e.g. "Line 2's corpus $S$ (broader: string theory, quantum gravity, holography, AdS/CFT, M-theory)". |
| 91 | 480 | "Hilbert--Pólya conjecture (in all of OpenAlex)" | terminology | Its CI cell is `---`, while the other census row (L473) says `census`, and L483 says `samples`; only "census" is explained in the caption. | Use one marker for census rows and define `---`/`samples` in the caption. |
| 92 | 489 | "among them are group theory" | grammar | *them* refers to "Those counts", but what follows are sections, not counts. | "among these sections are …". |
| 93 | 498 | "Order, lattices" | typo | Truncated MSC2020 label ending in a dangling comma (official name: "Order, lattices, ordered algebraic structures"; every other row in the table is complete). | Full name, or "Order and lattices". |
| 94 | 546 | "In zeta, use as a technique predominates" | clarity | The nominalized subject "use as a technique" forces a double-take before the verb, and "In zeta" has no head noun (same construction repeats in the next sentence). | "In the zeta query, use predominates as a technique". |
| 95 | 546 | "serve to calculate, with no claim" | clarity | Transitive verb "calculate" left without an object. | "serve to calculate quantities, with no claim…" or "are used for calculation". |
| 96 | 546 | "agreement on this criterion is" | grammar | Present "is α=0.69" here vs. past "was insufficient (α=0.58)" at L548 for the same kind of statement. | Use one tense for both (e.g., "was α=0.69"). |
| 97 | 550 | "gives 2 journal articles" | terminology | Digit "2" here, spelled "two journal articles" later in the same paragraph. | "gives two journal articles" (or digits throughout). |
| 98 | 550 | "was excluded for zero precision" | clarity | "for zero precision" reads as a purpose, not a cause. | "was excluded because it had zero precision". |
| 99 | 550 | "title and abstract indexed in OpenAlex" | grammar | Singular "title and abstract" for what are many indexed records. | "titles and abstracts indexed in OpenAlex". |
| 100 | 552 | "known relations in the field, selected" | clarity | Modifier "selected for relevance" can attach to "relations" or to "the qualitative part". | "…examines, selected for relevance (§…), known relations… and documents…" or make the subject of "selected" explicit. |
| 101 | 555 | "an ensemble is written where an individual would go" | clarity | Hard to parse on first reading (what is written, what goes where). | e.g. "the theory sums over an ensemble where a single geometry would stand". |
| 102 | 557 | "take the form of a primon gas" | clarity | An L-function cannot take the form of a gas; it is the Euler product that equals a partition function. | "…whose L-functions, expanded as an Euler product, yield the partition function of a primon gas". |
| 103 | 558 | "A family of extremal Kerr--Newman black holes" | grammar | Noun phrase with a relative clause but no main predicate, while every sibling bullet is a full sentence. | "A family of extremal Kerr–Newman black holes has coefficients that depend only on the golden ratio \cite{sonnino2024}." |
| 104 | 562 | "In matrix theory, proposed as a nonperturbative" | clarity | The participial phrase attaches ambiguously (to "matrix theory" or to the following subject "noncommutative tori"). | "In matrix theory—proposed as a nonperturbative formulation of M-theory—noncommutative tori appear…". |
| 105 | 563 | "built from category theory toward physics" | clarity | "built from … toward" pulls against itself. | "a relation built on category theory pointing toward physics". |
| 106 | 565 | "the Hilbert--Pólya operator" | terminology | The same marginal item is "the Hilbert--Pólya conjecture" at L550 and L554. | Pick one (or say explicitly that the conjecture's operator is the object meant). |
| 107 | 569 | "use those terms in another sense---or were not published" | grammar | Present "use" coordinated with past "were not published" under one adverb "almost always". | "…either use those terms in another sense…, or were not published in journals." |
| 108 | 569 | "none raises circularity" | terminology | Identical count restated at L578 as "none invokes circularity". | Use the same verb in both places. |
| 109 | 572 | "Self-reference as a logical limit" | grammar | Label-style phrase while the three sibling bullets (573–575) are full sentences. | "Self-reference is a logical limit \cite{lawvere1969,yanofsky2003}." or make all four labels. |
| 110 | 574 | "the dimension is still 1, 2, 4, or 8" | terminology | Digits here, spelled "dimension three" in the same sentence. | "…of dimension 3" or spell out "one, two, four, or eight". |
| 111 | 574 | "such as those that relate a bulk" | grammar | Plural "those" after singular "any physical correspondence". | "such as the correspondences that relate a bulk to its boundary". |
| 112 | 574 | "a question the literature reviewed does not raise" | clarity | Noun-modifier order delays the parse. | "a question that the reviewed literature does not raise". |
| 113 | 575 | "Elementary geometry is complete and decidable" | clarity | Repeats L573's "elementary geometry over the reals is complete and decidable \cite{tarski1951}", dropping the qualifier "over the reals". | Keep the qualified version only, or differentiate the two bullets. |
| 114 | 578 | "about 4 treat the relation" | terminology | Digit "4" in the same sentence as spelled "four invoke". | "about four treat the relation". |
| 115 | 581 | "sec:discusion" | typo | Label misspells "discussion" (one *s*). | `sec:discussion` (coordinate any `\ref` outside this range). |
| 116 | 588 | "as our data showed" | grammar | (tense) — past tense where the data claims elsewhere are present (L596, L600, L622 "The data show"). | "as our data show". |
| 117 | 590 | "describe nothing physical that is known" | clarity | "that is known" reads as a free modifier ("…, that is known"). | "describe no known physical structure". |
| 118 | 596 | "four invoke a proved separation" | terminology | Number spelled out; the same figure is "4 of 803" at L606 and all other counts are numerals. | "4 invoke a proved separation". |
| 119 | 596 | "what physics can consequently represent, situated within" | clarity | "situated" has no clear subject (it floats after the colon list). | "…and what physics can consequently represent within the contemporary mathematical paradigm". |
| 120 | 602 | "De Haro and Butterfield and Read and Møller-Nielsen" | punctuation | Two author pairs run together. | "De Haro and Butterfield, and Read and Møller-Nielsen". |
| 121 | 602 | "how many dispute it … was not measured" | grammar | Compound subject (two *how many* clauses joined by *and*) takes plural. | "were not measured", or recast: "The question of how many … was not measured". |
| 122 | 604 | "treats them as an object of study" | grammar | Plural *them* with singular "an object". | "treats them as objects of study in about 5". |
| 123 | 604 | "which functions as a toy model" | clarity | "which" attaches to "anti-de Sitter space"; the referent is AdS/CFT. | "AdS/CFT, formulated in anti-de Sitter space …, functions as a toy model". |
| 124 | 606 | "modular and automorphic forms" | terminology | Order reversed vs L614 "automorphic and modular forms". | Use one order throughout. |
| 125 | 606 | "which appear in 17 articles" | clarity | "which" grabs the nearest noun ("entire theories"); the methods are meant. | "The second is the methods that relate entire theories; these appear in 17 articles." |
| 126 | 612 | "That research is scarce is not evidence" | clarity | Stacked *is* stalls first reading. | "The scarcity of research is not evidence that the question lacks an object". |
| 127 | 614 | "those objects are the counterpart" | grammar | Plural subject, singular complement. | "are the counterparts". |
| 128 | 614 | "38 journal articles---866 records of all types" | claim | The verb *name* attaches to "38 journal articles", but the dash-aside implies the 866 name it (38 being the journal subset); the two numbers sit in apposition to different scopes, and 38/866 ≈ 4% journal share looks anomalous against the base corpus (L661). | "866 records of all types name it in the title or abstract, of which only 38 are journal articles" (verify both figures). |
| 129 | 616 | "practices unexamined the metaphysics" | clarity | Adverb splits verb from object. | "practices the metaphysics that its empiricist criterion excludes without examining it". |
| 130 | 620 | "Made from the paradigm of Section" | grammar | (preposition) — *made from* implies material. | "Made within the paradigm of Section…" / "Starting from the paradigm…". |
| 131 | 620 | "what it represents with it" | clarity | Three pronoun layers (*its own mathematics … what it represents with it … mathematics different from the mathematics*). | "what the discipline represents with that mathematics, and mathematics other than the kind it habitually uses". |
| 132 | 622 | "almost never in epistemological and metaphysical terms, nor the status" | grammar | (parallelism) — the adverbial interrupts before the second object of *discusses*. | "…discusses its foundations as questions of what exists and of how it is tested, almost never in epistemological and metaphysical terms, and rarely addresses the status of its mathematics as representation". |
| 133 | 622 | "From the theory of knowledge, the void of Line~1" | clarity | Opener reads as source, not viewpoint. | "From the standpoint of the theory of knowledge…". |
| 134 | 626 | "Future research follows two programs" | clarity | *follows* misreads as "comes after". | "Future research pursues two programs". |
| 135 | 631 | "arithmetic, algebraic, geometric, categorical" | punctuation | Four-item list lacks the final "and" used in every comparable list in the range (L600, L614, L616, L658). | "arithmetic, algebraic, geometric, and categorical". |
| 136 | 634 | "The objects that appear in both genres" | grammar | L628 promises "five questions", but this item and L635 ("Its genealogy…") are noun phrases. | Recast: "Which objects appear in both genres without being studied as one…?" and "How did classification under equivalence arise, as an antecedent…?" |
| 137 | 637 | "Question~3 calls for it" | terminology | Capital *Q*; L596 and L600 have lowercase "question~3". | Unify ("question~3"). |
| 138 | 641 | "in a cartesian closed category" | typo | Proper adjective. | "Cartesian closed category". |
| 139 | 645 | "the third of the things that the literature" | clarity | Awkward genitive. | "the third thing that the literature on toy models leaves open". |
| 140 | 645 | "made systematic (§\ref{sec:vacio})" | punctuation | The same section pointer `(§…)` appears twice in one sentence (also after "they are produced"). | Keep one. |
| 141 | 647 | "the symmetry class of its zeros" | clarity | "its" attaches to "the Euler product", but the zeros belong to the zeta function (cf. L598). | "the symmetry class of the zeta function's zeros". |
| 142 | 649 | "\cite[p.~28]{kaplan1964} \cite[pp.~15--16]{maslow1966}" | punctuation | Two citation groups run together with no separator. | Insert a comma (or semicolon) between them. |
| 143 | 649 | "the academy of physics" | clarity | Reads as a learned society. | "the physics academy" or "the academic physics community". |
| 144 | 656 | "Interviews with researchers on both sides" | grammar | Noun-phrase item among five interrogative items in the list. | "Who would be interviewed on both sides, and which of their sources would be read?" |
| 145 | 661 | "over 21 records" | clarity | Reads as ">21 records" rather than "on a base of 21" (same for "over 9 records"). | "on 21 records" / "on 9 records". |
| 146 | 661 | "alpha is not informative" | terminology | `$\alpha$` is used seven times in the same line, spelled out once. | Use `$\alpha$` (or spell out everywhere). |
| 147 | 661 | "was done, from title and abstract" | grammar | (article) — missing *the*, again later as "in title and abstract indexed in OpenAlex"; cf. "in the title or abstract" (L590, L614) and "from the title alone" in the same line. | "from the title and abstract", "in the title and abstract". |
| 148 | 661 | "relevance coincided in all of them" | clarity | *relevance* cannot coincide; the codes did. | "the relevance codes coincided in all of them". |
| 149 | 661 | "agreed on 9 of 10 records" | claim | If "the sample" is the cross-query sample, 13 > 10 is impossible; if it is another sample, the referent must be named. | Specify ("in the full sample…") or reconcile the numbers. |
| 150 | 668 | "as the manuals of measurement and proportion he left" | clarity | The trailing "as … show" clause has no clear host (does it support *knew thoroughly* or *drew*?), and "he left" is ambiguous (wrote vs left behind). | Split: "He used the tools of the geometry of his time, which he knew thoroughly; his manuals … and his work as a whole show it." |
| 151 | 668 | "opens the question of whether" | grammar | (collocation) — nonstandard. | "raises the question of whether". |
| 152 | 668 | "contribute significant tools for empirical verification" | grammar | (preposition) — *contribute* takes *to*. | "could contribute significant tools to empirical verification by other routes" (or "could yield … for"). |
| 153 | 670 | "one's idea for solving it … his technique" | grammar | (pronoun consistency) — switches from impersonal *one's* to gendered *his* (and *he fixes* below). | "one's technique … one fixes", or "their technique … they fix". |
| 154 | 670 | "whether it is the formulation itself that limits" | clarity | *limits* has no object. | "…that limits the solutions". |
| 155 | 672 | "prohibited in the state since 1913" | claim | The standard account is that Nevada banned gambling in **1909** and re-legalized it on March 19, 1931 (the 1931 in the sentence checks out); 1913 appears in sources describing laws that *loosened* or licensed social games, or as an (uncommon) ban date. | Verify against `nevada2016`; most likely "since 1909". |
| 156 | 672 | "beyond those that each tradition has instituted" | clarity | "those" (tools? possibilities?) has no clear antecedent. | "beyond the tools and possibilities that each tradition has instituted". |
| 157 | 675 | "Queries of the extensive part" | clarity | (low confidence) — "the extensive part" is undefined and opaque on first reading; if it is a defined term of the body, fine. | Otherwise reword, e.g. "Queries of the extensive part of the corpus" or the actual referent. |
| 158 | 677 | "Vocabulary matrix" | terminology | The same table is named two ways (heading "Vocabulary matrix" vs caption "vocabulary by dimension"). | Align (suggest caption: "Line 1: vocabulary matrix by dimension, …" or heading: "A.1 Vocabulary by dimension"). |
| 159 | 679 | "in title and abstract" | grammar | Missing article | "in the title and abstract" (or "in titles and abstracts"). |
| 160 | 679 | "an external seed, vocabulary of the field, or expansion" | grammar | Non-parallel articles (only the first item has one), and "whether" carrying three alternatives | "an external seed, part of the field's vocabulary, or an expansion". |
| 161 | 679 | "with its precision in its sample when that was measured" | clarity | Two possessives plus an unclear "that" (precision? sample?) slows first reading | "with its precision in the sample, where that was measured per term". |
| 162 | 679 | "P: relevant; C: internal conceptual" | clarity | The gloss labels lack a head noun ("internal conceptual" what?) | "(P: relevant; C: internal-conceptual)" or spell both out, e.g. "(P: relevant; C: conceptually internal)". |
| 163 | 843 | "terms of each relation and their origin" | clarity | (medium-low) — "each relation" is unreadable on first pass, since the groups include "Separations" and "Methods that relate theories" | "terms of each relation type" or name the grouping explicitly. |
| 164 | 843 | "Base corpus $S$ and black-hole stratum (§…)" | grammar | Verbless caption fragment | "From the base corpus $S$ and the black-hole stratum (§…)". |
| 165 | 944 | "the names of their three-character classes" | claim | No three-character code appears next to it; the class codes in the same appendix are five characters (e.g. **11M06** at L847, **18B25** at L885). | Verify against the definition file and rewrite (e.g. "their class codes such as 11M06" or "their lettered classes such as 11M"). |
| 166 | 948 | "Queries to the OpenAlex API of October 30, 2026, filter" | grammar | Reads as subject–verb ("queries filter …") and lacks an article/verb before the filter name | "Queries to the OpenAlex API of October 30, 2026, using the filter …" or "…, use the filter …". |
| 167 | 948 | "of October 30, 2026" | claim | The section dates all queries to one day while two rows carry later dates. | If 30 October is only the main batch, say so ("of 30 October 2026, with re-runs on 31 October and 3 November 2026"); else widen the date range. |

## Consolidated clean checks

Merged from the seven workers' statements of what they checked and found clean, deduplicated across ranges.

### Spelling

- An aspell pass over every range flagged only proper nouns, Latin, and technical terms — no misspellings in any of the seven ranges.
- US spelling is consistent throughout (*criticizes*, *organizing*, *hypothesized*, *relativized*, *cognizing*, *modeling*, *idealized*, *recognize*, *program*, *normalized*); the one British form, "analysed" (L94), sits inside the quoted Bhaskar passage. The only real aspell hit was lowercase *cartesian* (L641), reported as a typo finding.
- Proper nouns spelled consistently across ranges: Krippendorff, Al-Amoudi, Bhaskar, Kapustin, Gödel, Tarski, Lawvere, Caramello, OpenAlex, MSC2020, Hilbert--Pólya, Bost--Connes, Bruhat--Tits, Wheeler--DeWitt, Kerr--Newman, Yang--Mills.

### Em-dash and quotation-mark typography

- Every em-dash is an unspaced `---` in matched pairs in all seven ranges; no spaced em-dashes, no unicode dashes, no " -- ".
- `--` appears only as en-dash ranges and name pairs (CQ3--CQ6, 2000--2009, pp.~151--153, 70--86, 90--93, 144--204, Hilbert--Pólya, strong--weak, Coleman--Mandula, Löwenheim--Skolem, Bruhat--Tits) — correct everywhere it was checked.
- ``…'' `` quotation pairs are balanced on every line, with no straight quotes in prose (straight quotes occur only inside `\texttt` query strings, where they are correct); no doubled punctuation, no space before commas or periods, no double spaces; serial/Oxford commas consistent in every list checked.
- The only dash imbalance found is in the introduction (finding 20, L138); the odd dash counts on L602/L604/L622 are single terminal dashes introducing a final apposition — correct usage, not unmatched pairs.

### Capitalisation of `string theory` and `quantum gravity`

- Lowercase in every range where they occur (introduction, research paradigm, methods, results I, discussion); no "String Theory" or "Quantum Gravity" anywhere. Results II (501–580) contains no occurrence of "string theory" at all (only M-theory, Yang--Mills, AdS/CFT).
- The same discipline holds for critical realism, epistemic fallacy, law of the instrument, wicked problem, and digital humanities — all lowercase, no capitals anywhere.

### `Line 1` / `Line 2`

- Capitalised everywhere they occur: methods ("Line 1"/"Line 2" consistent in 257–383), results I (387, 389, 455), discussion (`Line~1`/`Line~2` at 606, 610, 614, 622, 661), appendix captions (L683, L843). No lowercase "line 1"/"line 2" in any range that has them.
- The introduction and the research paradigm contain no Line references at all — the check was not applicable there; the appendix worker also confirmed `Line~1`/`Line 1` spacing is consistent.

### Hyphenation

- Consistent in every range checked: man-with-a-hammer, non-empirical, post-computational, neo-Kantian, demi-regularities/demi-regularity, inter-coder, cross-query, black-hole stratum, well-worked, two-/three-dimensional, finite-dimensional, worldsheet, anti-epistemological; "toy models" (noun) vs "toy-model cross-query" (attributive) used correctly; "data set", "anti-de Sitter", "vacuum selection" self-consistent — apart from the individual findings flagged.

### Subject–verb agreement

- Checked clause by clause (sentence by sentence, in the long sentences too) in all seven ranges: no agreement break found, including "What is missing … are two things" (acceptable notional agreement), "which … belong to the verbal row", "Kapustin and Witten formulate", "Whether…limit…, is a question", "four invoke / none invokes / about 4 treat", "statistics … follow", "a discipline … formulates", "the identification … and the exploration … are applied".
- "Data" is consistently plural throughout ("data show", "data come", "data detect"). The only agreement-adjacent items are the individual findings (methods finding 12, results II findings 3 and 6, and the flagged discussion items).

### Tense

- Past for completed procedures and the study's counting, present for the article's framing, for statements of result, and for standing definitions ("The codebooks accompany the data", "The index changes over time"); past reserved for dated checks and for history (L668, L672) — consistent throughout, with the exceptions that are individual findings (introduction L111; discussion L588).

### Cross-reference style

- One rule everywhere: `Section~\ref` for top-level sections (sec:resultados, sec:paradigma, sec:metodos), `§\ref` for subsections.
- RQ/CQ numbering is continuous — RQ1 (296), RQ2–RQ4 (329–331, start=2), CQ1–CQ2 (301–302), CQ3–CQ8 (336–341, start=3) — and every pointer at line 353 (CQ4, CQ5, CQ6, CQ7+CQ8) plus "RQ2 includes black holes" (346) lands on the correct item; the table page cites (p. 175, p. 181, pp. 181–182, p. 184, p. 186) all fall inside the range pp. 173–186 cited at line 266.

### Numbers each worker reconciled

- **Abstract and introduction (68–160):** MSC2020 "63 sections" verified externally (63 two-digit top-level codes); section codes (70) mechanics and (86) geophysics correct and "about ten" in range plausible; "fewer than one per thousand" correct for 17 of 26,546; 247 / 178 / ~5 internally consistent; 17 with 7 on homological mirror symmetry internally consistent (finding 4 flags the hedge).
- **Research paradigm (161–256):** every counted list matches its number — four functions ↔ four enumerated; three kinds of idealization ↔ three; three steps ↔ three; three modes ↔ two columns + third gradient; three things ↔ first/second/third; two things ↔ two items; two operations ↔ two; two steps ↔ two; two faces ↔ two; three stretches ↔ three; three possibilities ↔ logical/natural/epistemic; three triangle points ↔ three sides. No claim-type findings in this range.
- **Methods (257–383):** "46 of the 63" verified against the official MSC2020 PDF (63 two-digit classes; exclusions 00+01+97 = 3, 70–86 = 10 classes — 70, 74, 76, 78, 80, 81, 82, 83, 85, 86 — 90–93 = 4; 63 − 17 = 46 ✓); "170 of the 924 records … (18.4%)" = 18.40% ✓; "417 of the 1,752 … (23.8%)" = 23.80% ✓; "seed 7" = `seed=7` ✓; "365 … and 377", "92 and 93" support "fewer records than two separate filters" ✓; α = 0.61 / 0.76 internally consistent; dates (Oct 29–30, Oct 30, Nov 3, Nov 21) consistent; "two lines" = 2, "four methods" = 4, "Three sets of terms" = 3, "three senses" = 3, "three levels" = 3, "three criteria" = 3 (named identically at 319/353/373), "seven criteria" = exactly 7 items (359–365), "two strata" = 2 (346, 371), "three positions" consistent (274, 363).
- **Results I (384–500):** 38/1,284 = 3.0% ✓; 26,546/55,094 = 48% ✓; 2+3+10+5 = 20 and ~4 = 2/20×38 (matches CI 1–11) ✓; the per-thousand column matches the ~ estimates (33.20↔~880, 7.80↔~208, 7.20↔~190, 5.30↔~140, 1.80↔~47, 1.50↔~40, 1.40↔~36, 0.60↔~17, 0.15↔~4, 0.20↔~5) ✓; period ratios ×1.2/×2.2/×1.7/×3.1/×2.3/×0.6/×1.05 match the period values ✓; paragraph figures match Table 1 (880, ~208→"about 210", 190, 140, 47, 40, 36, 17, 368, 247, 178) ✓; 7 dimensions = six + methodological ✓; connector totals 1,754/1,865/497 correctly differ from Terms 1,757/1,940/517 ✓; "two records" = 1 + 1 ✓; 297+213+136+105 = 751 = "several hundred" ✓; "about 75" matches table row 500 ✓; 46 searched = 46 of 63 ✓; "about 32"/"about 65" internally consistent ✓.
- **Results II (501–580):** 803 works / four works / none circularity agree between 569 and 578; α = 0.69 "provisional" vs α = 0.58 "insufficient" consistent with the stated thresholds; "About 213 journal articles" (562) consistent with "no physics works on $\Fun$" (550); Dyson's three classes ↔ R, C, H and "no real division algebra of dimension three" correct as written; "19 of 26" supports "predominates".
- **Discussion and conclusions (581–673):** repeated numbers cross-checked — 213 (L596/L614), 17 (L596/L614), 300 (L606/L614), 4 of 803 (L596/L606), "generous bound" (L602/L661), side criterion α = 0.58 (L606/L661) — all agree.
- **Appendix (674–978):** captions match their tables (L683 "Line 1" ↔ Line 1 block; L843 "Line 2" ↔ Line 2 block; L952 "two lines" ↔ blocks at L957 and L968); every precision row spot-checked has P + C ≤ sample (e.g. L746 "P 8, C 2 of 13", L749 "P 14, C 0 of 14"); group totals ordered "in journals ≤ in all records" throughout; the only number/wording mismatches there are findings 9 and 11 of this report.

### Lists, captions, and figures

- Figure labels agree with the body text and citations (Bhaskar p. 200/201, Kant A158/B197, Gödel/Tarski/independence, verbal/mathematical rows); caption end-punctuation is consistent across L683/L843/L952; Results II rows 501–541 are data only with consistent formatting, and no caption or footnote falls inside 501–580.

### Limits of the check

- Citation keys, bibliography entries, and quoted page numbers were not verified (outside the assigned ranges), and each worker read only its own range.
- Results I could not verify the journal counts (28, 23, 83, 169, 385), the percentages 44/30/28/18/17 (Table `tab:consultas`), "group theory ~125", "category theory ~65", or whether "Weil's columns" is defined before line 384.
- Results II could not check row values against their column headers (the headers lie before line 501); the discussion could not verify whether `sec:discusion` is referenced elsewhere or where "representation in its three senses" (L586) is defined.
- No file was created or modified, no git command was run, and nothing in `main.tex` was edited.

