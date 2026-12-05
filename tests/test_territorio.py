r"""Backs Table ``tab:territorio``: the 46 rows of the territory and the
summary sentence of §4.2 (TST-001 §6.5).

The manuscript prints, per MSC2020 section, the journal corpus of the ``S``
stratum, the journal corpus of the black-hole stratum, the stratified estimate
of relevant works and its 95 % Wilson interval; the paragraph of §4.2 then
counts how many of the searched sections have relevant works. This module
recomputes every one of those numbers from the round's shipped JSON — the same
codification and registry files the other Line-2 tests read — and asserts each
one against the cell the manuscript prints it in, so a rephrased cell or a
changed figure fails here.

Fixtures (all declared in ``instrument.harness.FIXTURES``, read in place
through ``load_fixture``; no round script runs):

* ``datos/linea2/registro/lista_muestras.json`` — the journal corpus of each
  stratum: ``total_revista`` of the entries without ``ronda``, which are the
  two count columns of the table;
* ``datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json`` — the
  blind sample whose ``clase == "R"`` records are the pertinent ones;
* ``datos/linea2/registro/codif_sec20_2026-11-01.json`` — the recoded sample
  of section 20, which replaces that section's sample (the round's rule).

Computation: per stratum the registry holds, ``stratified_estimate`` of
``instrument.harness`` over ``(total_revista, pertinent, sample size)`` —
``round(N * p / n)`` and the two rounded Wilson bounds (``Z = 1.96``) — summed
over the ``S`` and black-hole strata. A section with no registry entry
contributes nothing, which is what prints ``0 & 0`` and ``---`` for MSC 41;
sections 40 and 43 have a single stratum. Comparisons are exact integers, as
printed: the round's ``comprobar(..., tol=0)`` for this table reads the rows
out of the article and reports zero mismatches, and this module re-expresses
that check against ``main.tex``.

Anchors: the six cells of every row of ``\\label{tab:territorio}`` through
``instrument.harness.table_rows`` / ``row``, and the sentence ``of the 46
MSC2020 sections searched, 43 have relevant works``.
"""
from __future__ import annotations

import re

import pytest

from instrument.constants import N_SECTIONS
from instrument.registry import SAMPLES, TOTALS, strata
from instrument.harness import (
    load_fixture,
    read_manuscript,
    row,
    stratified_estimate,
    table_rows,
)

TABLE = "tab:territorio"


# Anchors of main.tex, both exact: the table's label and the §4.2 sentence.
_SECTION_CODE = re.compile(r"\d{2}")
_SUMMARY = re.compile(
    r"of the (\d+) MSC2020 sections searched, (\d+) have relevant works"
)

# Cell grammar: figures with the manuscript's separators (`,` in main.tex,
# `\,` in the delivered round), the estimate optionally carrying `$\sim$`,
# and the interval as `lo--hi` — or `---`, which the round reads as (0, 0)
# (the interval of an empty stratum).
_FIGURE = r"\d[\d,\\]*"
_COUNT = re.compile(_FIGURE)
_ESTIMATE = re.compile(r"(?:\$\\sim\$)?(" + _FIGURE + r")")
_INTERVAL = re.compile(rf"({_FIGURE})--({_FIGURE})")


def _to_int(text: str) -> int:
    """A printed figure as an int: every non-digit is a separator."""
    return int(re.sub(r"\D", "", text))


def _count(cell: str) -> int:
    """The journal corpus of a count cell (``86``, ``2,805``, ``2\\,805``)."""
    match = _COUNT.fullmatch(cell)
    if match is None:
        raise ValueError(f"not a count cell of {TABLE}: {cell!r}")
    return _to_int(match.group(0))


def _estimate_cell(cell: str) -> int:
    """The relevant-work estimate of a cell (``$\\sim$822``, ``0``)."""
    match = _ESTIMATE.fullmatch(cell)
    if match is None:
        raise ValueError(f"not an estimate cell of {TABLE}: {cell!r}")
    return _to_int(match.group(1))


def _interval_cell(cell: str) -> tuple[int, int]:
    """The printed 95 % CI; the round reads ``---`` as the pair (0, 0)."""
    if cell == "---":
        return (0, 0)
    match = _INTERVAL.fullmatch(cell)
    if match is None:
        raise ValueError(f"not an interval cell of {TABLE}: {cell!r}")
    return (_to_int(match.group(1)), _to_int(match.group(2)))


def _relevant(code: str) -> tuple[int, int, int]:
    """The table's estimate and interval bounds of a section, as printed."""
    return stratified_estimate(strata(f"sec:{code}"))


# The section codes the table carries, in print order: the parameters of the
# row tests, so a row added to or dropped from tab:territorio changes the
# collection (and test_the_table_carries_one_row_per_section fails on count).
SECTION_CODES: tuple[str, ...] = tuple(
    cells[0]
    for cells in table_rows(TABLE)
    if _SECTION_CODE.fullmatch(cells[0])
)


def test_the_table_carries_one_row_per_msc_section() -> None:
    """All 46 rows of tab:territorio, one per searched MSC2020 section."""
    assert len(SECTION_CODES) == N_SECTIONS, SECTION_CODES
    assert len(set(SECTION_CODES)) == len(SECTION_CODES), SECTION_CODES


@pytest.mark.parametrize("code", SECTION_CODES)
def test_territorio_row(code: str) -> None:
    """One row: journal corpus of S and of BH, estimate, 95 % Wilson interval.

    Each figure is parsed out of its cell of ``main.tex`` and asserted equal
    to the value recomputed from the shipped registry and codification —
    exact integers, the round's own rounding for this table.
    """
    cells = row(TABLE, rf"^{code}$")
    assert cells is not None, f"{TABLE} has no row for MSC {code}"
    assert len(cells) == 6, cells
    _msc, _section, journal_s, journal_bh, relevant, interval = cells

    # the two count columns are the journal corpus of each stratum
    key_s, key_bh = (f"sec:{code}", "S"), (f"sec:{code}", "BH")
    assert _count(journal_s) == TOTALS.get(key_s, 0), (
        f"MSC {code}: Journal S prints {journal_s!r}, "
        f"the registry has {TOTALS.get(key_s, 0)}"
    )
    assert _count(journal_bh) == TOTALS.get(key_bh, 0), (
        f"MSC {code}: Journal BH prints {journal_bh!r}, "
        f"the registry has {TOTALS.get(key_bh, 0)}"
    )

    # the estimate and the summed Wilson bounds of the S + BH strata
    estimate, lower, upper = _relevant(code)
    assert _estimate_cell(relevant) == estimate, (
        f"MSC {code}: relevant prints {relevant!r}, recomputed {estimate}"
    )
    assert _interval_cell(interval) == (lower, upper), (
        f"MSC {code}: CI prints {interval!r}, "
        f"recomputed {lower}--{upper}"
    )


def test_summary_sentence_counts_the_sections_with_relevant_works() -> None:
    """§4.2: 46 sections searched, 43 of them with relevant works."""
    match = _SUMMARY.search(read_manuscript())
    assert match is not None, "the §4.2 summary sentence left main.tex"
    searched, with_works = int(match.group(1)), int(match.group(2))

    # 46: the rows the table carries, and the suite's shared constant
    assert searched == len(SECTION_CODES), SECTION_CODES
    assert searched == N_SECTIONS, searched

    # 43: the sections whose recomputed estimate is above zero
    computed = sum(1 for code in SECTION_CODES if _relevant(code)[0] > 0)
    assert with_works == computed, (
        f"main.tex says {with_works} sections with relevant works, "
        f"recomputed {computed}"
    )
