# MRG-001 — plan for the class conversion of this manuscript

| Field | Value |
|---|---|
| **id** | `MRG-001` |
| **title** | Plan for the conversion of the delivered `article` manuscript to the family's `amsart` and biblatex shape |
| **status** | plan — nothing of it has been applied |
| **date** | 2026-12-02 |
| **version** | 1.0 |

Scope: the first structural conversion of this repository. There is no
earlier integration commit to three-way against — the manuscript is the
one delivered in round `v1` (`chore: add manuscript sources as received`,
promoted to the build path in `chore(layout): place received sources at
their build paths`), and the only change made to it since is the page-1
date line of `fix(frontmatter)`. The diff the waves reconcile is therefore
*delivered → family target*. Every number below was measured from
`main.tex` at HEAD and from the reference repository `05-kkgt`; the gates
quote the baseline of the current build (`build/document-v0.1.0.pdf`, 59
pages).

## 1. Current state (measured)

| Property | Value |
|---|---|
| Class | `article`, `11pt, a4paper` |
| Preamble | 1673 characters: `iftex` with a `fontspec` branch, `babel[english]`, `amsmath,amssymb`, `longtable,booktabs,array,multirow`, `enumitem`, `tikz`, `hyperref[hidelinks]`, `geometry[margin=3cm]`, `hyphenat[htt]`, `\emergencystretch 3em` |
| Custom macros | `\pendiente` (defined, **0 uses**), `\Fun` (defined, 13 uses) |
| Frontmatter | `\title{…\\ \large …}` without a short form; one `\author{…}` carrying the four names, both affiliations and the correspondence address inline; `\date{…}` already wrapped in the `selfcite` version markers |
| Body order | `\maketitle` → `abstract` → the author's own `Keywords:` line → `\tableofcontents` |
| Structure | 7 sections, 24 subsections, 46 `\paragraph`, `\appendix` with one section and starred subsections |
| Floats | 5 `table` + 4 `longtable` + 1 `figure` (a TikZ triangle), all `[ht]`; `\includegraphics` = 0 |
| References | 199 `\bibitem` inside `thebibliography`, 299 `\cite` in all forms, 199 distinct keys — the three sets are identical |
| Cross-references | 42 labels, 165 `\ref` (32 distinct), 0 dangling, 10 labels never referenced |
| Marks and counters | `\witness` 0, `\testref` 0, `\tier` 0, `\Lean` 0; `selfcite` markers 1 pair present, `counts` markers 0 (the repository's `counts.ts` marks no region yet) |
| Build baseline | `^!` 0 · Overfull 1 · Underfull 21 · `Float too large` 0 · undefined citations 0 · undefined references 0 · 59 pages |

## 2. Target state (the family line)

- `\documentclass[11pt,reqno]{amsart}` with `\pdfoutput=1`,
  `\usepackage[utf8]{inputenc}` + `[T1]{fontenc}` (the `fontspec` branch
  goes), `\DeclareUnicodeCharacter{2212}{-}`, `mathtools`, `float`,
  `graphicx`, `xcolor` with `linkred`, biblatex
  `[backend=biber,style=numeric,sorting=nyt,giveninits=true,doi=true,url=true,isbn=false]`,
  `\addbibresource{src/bibliography.bib}`,
  `\AtEveryBibitem{\iffieldundef{doi}{}{\clearfield{url}}}`, `hyperref`
  with `colorlinks` instead of `hidelinks`.
- Kept from the author: `babel[english]`, `longtable`, `booktabs`,
  `array`, `multirow`, `enumitem`, `tikz`, `geometry[margin=3cm]`,
  `hyphenat[htt]`, `\emergencystretch`, his `\Fun` and `\pendiente`.
- Frontmatter: `\title[short]{…}` without `\large`, four `\author[]`
  blocks each followed by its `\address` and `\email` in declaration
  order, `\renewcommand{\datename}{\textbf{Received:}}`, the date line
  that already exists, `\keywords{…}` built from the author's own keyword
  line, and `\begin{abstract}` … `\end{abstract}` **before** `\maketitle`.
- Bibliography: the manual `thebibliography` block is deleted and
  `\printbibliography` takes its place — the records it needs exist since
  `feat(citations)`.

## 3. Zones the conversion touches, and the ones it must not

| Zone | Sites | Treatment |
|---|---|---|
| Preamble | 1 block | replaced by the family preamble above |
| Title | 1 | short form for the running head; `\large` dropped |
| Byline | 4 authors, 2 affiliations, 1 correspondence line | split into `\author[]` + `\address` + `\email`, grouped as the reference repository groups the same four authors |
| Date line | 1 | kept byte-identical; only `\datename` is added |
| Abstract and keywords | 2 | the author's text moves into the `abstract` environment before `\maketitle`; his `Keywords:` line becomes `\keywords{…}` |
| Table of contents, appendix | 2 | untouched |
| Body | every section | **no edit**: the conversion is preamble and frontmatter only, and the proof is a text diff of the body before and after |
| Bibliography | 199 items | one swap, after which biber sorts `nyt` |
| Marks, shims, counts regions | 0 | nothing to shim (measured 0 uses of the mark macros) and no region to restore: this repository's `counts.ts` marks none |

Two items of the sibling playbook do **not** apply here and are recorded
so the wave does not look for them: there are no mark macros to carry as
deprecated shims, and no counts regions to restore before the build can
pass.

## 4. Conflict classes

| # | Class | Count | Resolution |
|---|---|---|---|
| 1 | Class and preamble | 1 block | replace; the author's package set is kept where his body needs it |
| 2 | Title block | 1 | short title + no size command |
| 3 | Byline and addresses | 4 + 3 | `\author[]`/`\address`/`\email` interleaved, names in plain Unicode (no `~` inside a name: the running head prints `ORDÓ NEZ` otherwise) |
| 4 | Date line | 1 | unchanged, `\datename` added |
| 5 | Abstract / keywords placement | 2 | moved before `\maketitle` |
| 6 | Bibliography | 1 block, 199 items | swapped to biblatex; the printed order changes to `sorting=nyt` |
| 7 | Floats | 10 | untouched; amsart sets `\floatpagefraction = .9`, so the deferral trap is a watch item, not an edit |
| 8 | Packages | 2 (`fontspec` branch, `hyperref` options) | dropped/replaced; `hyphenat` and `geometry` stay with the author |

## 5. Wave plan

| Wave | Content | Gate | Risk |
|---|---|---|---|
| W1 | round as received | landed: `chore: add manuscript sources as received`, `chore(layout): place received sources at their build paths` | — |
| W2 | class conversion (zones 1–6) | `pnpm run type-check`; `grep -c '^!' build/main.log` = 0; `Float too large` = 0 against the baseline; Overfull ≈ 1; the page-1 line read with `pdftotext`; the body text diff empty | highest: it is the only wave that edits `main.tex` |
| W3 | citations | landed: `feat(citations)`, `chore(build): run the csl schema gate inside validate` | — |
| W4 | Lean | not applicable: no `lean/`, no `\Lean{}` (measured) | — |
| W5 | figures | not applicable: 0 `\includegraphics`, one inline TikZ diagram, empty generator registry; the genericness question raised by the operator is under audit and becomes a specification if a change is recommended | — |
| W6 | numerical port (`TST-001`) | `uv run pytest tests/ -q` and `-m slow` reported as two numbers; `verify:py` returns to `verify`; the manuscript's numbers parsed from their own sentences | medium: the port must reproduce the round's shipped outputs |
| W7 | witness and counts | not applicable as marks (0); the counter table of `counts.ts` and the counts regions of `main.tex` are written with W6, since a count the manuscript does not state has no region | low |
| W8 | close | `pnpm run validate` twice, the coverage audit at rest, `chore(build)` regenerating the artifacts once the tree is quiet | low |

## 6. Do not port

- The author's date and version block: the build generates `last
  modified` from `SOURCE_DATE_EPOCH` and owns the version token (the line
  already carries the standard form).
- No legacy alphabet and no mark macros: measured at 0, so no shim block
  and no claim-by-claim migration.
- `\pendiente` is defined and never used: reported, never deleted.
- No figure generators and no image files: the four analysis figures stay
  under `rounds/v1/datos/figuras/`, and `scripts/figures` keeps its empty
  registry.
- No `\thanks` DOI: the repository has no Zenodo record yet; the footnote
  gains it with `REL-001`.

## 7. Gaps stated as gaps

- This plan measures structure, not prose: the text is counted, not
  proofread.
- `\newtheorem` and `\numberwithin` of the sibling checklist are not
  applied: the manuscript has no theorem environment and no displayed
  equation to number. They become relevant only if the author adds either.
- `\graphicspath{{images/}}` is not added while there is no `images/`.
- The MSC classification for `\subjclass` is absent from the delivered
  source and is an editorial decision: it goes to the principal author
  with verified codes, not into W2 by default.

## 8. Decision log

| # | Question | State |
|---|---|---|
| 1 | `\subjclass` (MSC 2020) for the title page | open — the principal author's word; a proposal with verified codes accompanies it |
| 2 | `\thanks` with the concept DOI | blocked until `REL-001` mints the record |
| 3 | Plain Unicode author names vs the accent escapes the reference repository's declarations carry | open — proposed as plain Unicode (the checklist's audit rule); one line of the operator's word settles it |
| 4 | Genericness of the no-figure and no-lean shape | audit in flight; a specification follows only if it recommends a change |

## 9. Bring-up list for the principal author

The items that belong to him are collected in `DEC-001`: the records no
authority could confirm, and the MSC classification. Nothing in this plan
is applied to `main.tex` before W2 is ordered; W2 itself carries no
editorial decision of his — it is structure.
