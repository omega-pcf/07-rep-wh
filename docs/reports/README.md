# docs/reports/ — specific reports

| Field | Value |
|---|---|
| **Document** | `docs/reports/README.md` |
| **Status** | In force |
| **Version** | 1.0 (generic template + local index) |
| **Date** | 2026-11-17 |
| **Scope** | The reports convention of the family: what a report is, how it is named and headed, and the index of the reports of *this* repository |

Reports are the *specific* material of the documentation: per-site
inventories, decision logs, verdict tables, audits and incident records
tied to one repository state. The generic, portable documents live one
level up in `docs/` (`README.md`, `architecture.md`, `citations.md`,
`figures.md`, `installation.md`, `style-guide.md`, `usage.md`,
`witness-contract.md`, `style/grammar.md`); a report is what a generic
rule *refers to* for its concrete instances. Anything tied to one
repository state goes here — never to a document at the `docs/` root: the
applied inventory of the placement criterion, the counters, the verdicts
and the pending rows are archived here, and the documents at the `docs/`
root are rules and rationale only.

## Naming

`YYYYMMDD_<ID>_<slug>.md` — ISO date of the report, stable id, slug in
kebab-case. The id is `<AREA>-<NNN>` with a sequence number that never
reuses a retired number; the area names the concern, e.g. `DEC`
(decisions), `WIT` (witness), `FIG` (figures), `AUD` (audits), `CIT`
(citations), `MRG` (merges), `SEC` (sections). A proposal that changes
the pipeline or a shared artifact is not a report: it is a specification
under `docs/specs/`, same naming, `SPEC-NNN` id.

## Report header

Every report opens with its title and an ISO field table:

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <applied / report only / snapshot / pending — the honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |
```

A scope paragraph follows, naming the repository and, where relevant, the
commit the report was written from. Statuses are never optimistic: a
report that changed nothing says `report only`, and a row left to the
author says so.

## Index

The index of the reports of this repository is the table at the end of
this file, under *Reports of this repository*. Its columns are
`id · title · status · date · file`, one row per report, ordered by date.

## Snapshots

Reports are snapshots: their line numbers refer to the manuscript as
written and move with concurrent editing; the sentence tail (or the id)
identifies each site. A report is never edited to follow the manuscript —
a later state is a later report.

---

## Template for a new report

```markdown
# <Title>

| Field | Value |
|---|---|
| **id** | `AREA-001` |
| **title** | <full title> |
| **status** | <honest state> |
| **date** | YYYY-MM-DD |
| **version** | 1.0 |

**Scope.** <what this report holds, which repository, which commit if it
matters, and what it deliberately does not touch.>

<Body: the inventory, the table, the verdicts, the incident — with the
evidence and the method.>

---

## Related documents

- `docs/witness-contract.md` §6 — the generic rule this report instantiates (`docs/citations.md` §8 is only its index).
- `docs/witness-contract.md` — why the device exists.
```

---

## Reports of this repository

| id | title | status | date | file |
|---|---|---|---|---|
| `SCF-001` | Scaffold of 06-law-instrument: donor, method, layout and gate status | applied | 2026-12-02 | [20261202_SCF-001_scaffold_and_gate_status.md](20261202_SCF-001_scaffold_and_gate_status.md) |
| `CIT-001` | The 199 reference records of `citation.csl.json` and their per-row verification | applied | 2026-12-02 | [20261202_CIT-001_199_record_verification.md](20261202_CIT-001_199_record_verification.md) |
| `PEND-001` | Wave status: what is closed, what is open, what waits on an order | live list | 2026-12-02 | [20261202_PEND-001_wave_status.md](20261202_PEND-001_wave_status.md) |
| `MRG-001` | Plan for the conversion of the delivered `article` manuscript to the family's `amsart` and biblatex shape | plan — nothing applied | 2026-12-02 | [20261202_MRG-001_class_conversion_plan.md](20261202_MRG-001_class_conversion_plan.md) |
| `TST-001` | Reconnaissance of the delivered round and its port plan for the verification suite | report only | 2026-12-02 | [20261202_TST-001_reconnaissance_and_port_plan.md](20261202_TST-001_reconnaissance_and_port_plan.md) |
| `AUD-001` | Genericness of the adapter without an external figure and without a Lean project | report only | 2026-12-02 | [20261202_AUD-001_no_figure_no_lean_genericness.md](20261202_AUD-001_no_figure_no_lean_genericness.md) |
| `DEC-001` | Decisions that belong to the principal author: the remnants of the first merge | open — awaiting the principal author | 2026-12-02 | [20261202_DEC-001_open_author_decisions.md](20261202_DEC-001_open_author_decisions.md) |
| `HAND-001` | Handoff of the first merge wave | open — for the principal author | 2026-12-03 | [20261203_HAND-001_handoff.md](20261203_HAND-001_handoff.md) |
| `HAND-002` | What is open, for the principal author | open — awaiting the principal author | 2026-12-03 | [20261203_HAND-002_author_handout.md](20261203_HAND-002_author_handout.md) |
| `QRY-001` | The eight precision samples without a journal filter | report — executed, nothing changed | 2026-12-03 | [20261203_QRY-001_sample_filter_recheck.md](20261203_QRY-001_sample_filter_recheck.md) |
| `PRF-001` | Proofread of the manuscript prose | report — findings only, nothing edited | 2026-12-03 | [20261203_PRF-001_proofread.md](20261203_PRF-001_proofread.md) |
| `RND-001` | Removal of the received round from the repository | applied | 2026-12-03 | [20261203_RND-001_rounds_removal.md](20261203_RND-001_rounds_removal.md) |
| `AUD-002` | Coverage of the provenance diff and confinement of the proofread | open — the claim-affecting pairs await review | 2026-12-05 | [20261205_AUD-002_provenance_diff_and_proofread_coverage.md](20261205_AUD-002_provenance_diff_and_proofread_coverage.md) |
| `AUD-003` | Meaning changes the proofread introduced | open — awaiting the principal author | 2026-12-05 | [20261205_AUD-003_proofread_meaning_changes.md](20261205_AUD-003_proofread_meaning_changes.md) |
