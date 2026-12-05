# HAND-002 — handout for the principal author

| Field | Value |
|---|---|
| **id** | `HAND-002` |
| **title** | What is open, for the principal author |
| **status** | open — awaiting the principal author |
| **date** | 2026-12-03 |
| **version** | 1.0 |

Everything below stands on its own: no other report has to be opened to
understand an item. The wave log (`HAND-001`) and the decision record
(`DEC-001`) stay as archival detail.

## Where the paper is

Converted to the house format (`amsart` + biblatex) with the body
unchanged from what was received — an empty text diff from the first
section to the end of the appendix; 57 pages, no overfull box, no
undefined reference. Its 199 references carry a URL that confirms each
one. Every number printed in the tables and the prose is recomputed from
the shipped data by a test suite of 208 checks, all green, and the build
gates are green. The repository is local only: no remote, no tag, no
release.

## Open decisions — three, all about the mathematics of the paper

### 1. The classification of the paper (MSC 2020)

The title page needs `\subjclass`. Proposed, with every title read on the
official AMS list:

```latex
\subjclass[2020]{Primary 83C45, 81T30, 81P05, 00A30; Secondary 00A35, 62P25}
```

| Code | Official title | What it names in this paper |
|---|---|---|
| 83C45 | Quantization of the gravitational field | the object of study: the corpus of quantum gravity |
| 81T30 | String and superstring theories; other extended objects (e.g., branes) in quantum field theory | the second named theory of the corpus (string theory, toy models, dualities) |
| 81P05 | General and philosophical questions in quantum theory | the actual work: testability, foundations, examined from outside the discipline |
| 00A30 | Philosophy of mathematics | the thesis: whether mathematics represents what it represents |
| 00A35 | Methodology of mathematics | the same thesis stated as a question about method |
| 62P25 | Applications of statistics to social sciences | the method: counts, blind samples, Wilson intervals, inter-coder α |

`68V20` (formalisation with theorem provers) was left out on purpose: it
is the family's habitual secondary, but this manuscript proves nothing, so
it would classify a habit rather than the paper.

**Ruled by Victor on 2026-12-04 and applied**: the line sits after
`\keywords` on the title page and renders as *2020 Mathematics Subject
Classification. Primary 83C45, 81T30, 81P05, 00A30; Secondary 00A35,
62P25.*

### 2. The dates of the queries, and the eight samples without a journal filter

Section 3.5 states that samples were *always from journal articles*. The
round's own log shows eight term-precision samples with no journal filter
(structural realism, mathematical representation, Kant, epistemology,
falsifiability, landscape, metaphysics, ontology), and the appendix dates
the whole table to one day while two of its rows carry later dates.

This is agreed and applied (ruled by Victor on 2026-12-04): **every query
gets its own date, and the eight samples are re-run with the filter.**
The re-run is done and the manuscript says so:

> The samples were drawn with the random sampling function of OpenAlex
> and seed 7, always from journal articles — the eight precision samples
> of Line 1 that were first run without that filter are re-run with it.

Criterion 4 needed no change: it is true once the eight are re-run.

**The falsifiability term stays in the vocabulary** (same ruling). The
criterion is per term, and the term the group's stratum actually carries
(`testability`) has its own coded evidence — 70 journal records, 6
relevant — which the round already used; the 20-record sample of the group
string is evidence about the string, not about the term. Excluding it
would have taken the *Terms* of the Methodological row from 1,940 to about
107. QRY-001 holds the numbers.

The re-run is done. It
changes almost nothing: seven of the eight terms keep their status, so no
term enters or leaves any vocabulary and seven rows of `tab:dimensiones`
cannot move. The eighth, falsifiability, would flip to excluded on its
20-record sample (no relevant work in it), but the round's own coded
evidence contradicts that — `testability` was coded on 70 journal records
with 6 relevant — so it is reported as an inconsistency to resolve and
was **not** applied.

What is at stake if it ever is: the *Methodological* row alone. Dropping
the whole tested group would take its *Terms* from 1,940 to about 107,
and its estimate would fall sharply, because stratum B is 1,652 of the
1,865 journal records of that dimension. Section 3.5 needs the filter
stated for the precision samples, or *always* qualified: without it their
pools are 30–60 % larger, and structural realism's pool of 32 against a
journal pool of 4 triggers the *“or in all of them if there are fewer”*
clause — a census of four. One caveat that belongs with all of it: part
of every difference is the index drifting since 30 October, not the
filter — re-running the shipped URL today returns a different sample than
the one recorded.

### 3. Whether to restate anything in section 3.4

The caption of `tab:dimensiones` was corrected to what the data says:
*“All dimensions stopped expanding: six by the 5 % rule within three
rounds, the methodological one only at the fourth.”* The prose of section
3.4 states the stopping rule correctly (a round contributing fewer than
5 %, or four rounds). No other sentence claims saturation. Nothing is
pending here unless a different wording is wanted.

## Settled, recorded here only so nothing is re-opened

- **The subsample sentence** now gives the counts it measured: 170 of 924
  records of Line 1 (18.4 %) and 417 of 1,752 of Line 2 (23.8 %).
- **The per-thousand column** prints two decimals throughout.
- **The page format** is letter, with the house class.
- **`tamayo2009` keeps 2009**: the earliest year attached to the
  edition's ISBN, the year the literature already cites with *5ta
  edición*; 2012/2014/2019 are later printings of the same ISBN, and the
  Biblioteca Nacional has no record of the edition.
- **`programa` carries no date**: it is a work in preparation.
- **`sierra2009`** now names its volume in full — *Mathematical Physics
  and Field Theory: Julio Abad, in Memoriam*, 2009 — the ISBN and the
  year verified against the publisher and two independent chapter
  references.

## Noted, not for a decision

- The six data findings raised while building the tests are all answered:
  the saturation caption (corrected and now tested), a stale round-2 file
  (the tests read the final round-3 state instead), a script of the round
  that no longer runs (nothing printed depends on it), a fixture whose
  totals differ from the printed table by twenty-seven records (the tests
  read the files the table was built from), the subsample percentage
  (counts printed), and a script that reproduces the classification the
  paper says was discarded (not used as a check).
- Two duplicated fixture readers inside the test suite and the family
  wording that still counts five repositories are **migration work**:
  they belong to the pass that completes the migration and to the release
  that follows, not to a decision about the paper.
- The prose has now been proofread end to end: 167 findings, all of them
  wording, agreement, punctuation, terminology or clarity, and none that
  changes a number or an argument — the thirteen that touch a figure are
  listed first. They are collected in `PRF-001` with a line number and a
  suggested correction each; nothing was edited, because the sentences are
  the author's.
