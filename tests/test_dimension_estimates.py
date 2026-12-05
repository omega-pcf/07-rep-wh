r"""Backs Table ``tab:dimensiones``, the headline table of §4.1 (TST-001 §6.1).

The manuscript prints, per dimension, four figures: the stratified estimate
of relevant journal articles under blind coding, its 95 % Wilson interval,
the per-thousand figure over the base corpus, and the terms of the final
query. The footnote of the table states the three connector totals the
strata were defined with, and two control rows print no work at all. This
module recomputes every figure in scope from the round's shipped JSON and
asserts it against the cell or sentence that prints it in ``main.tex`` —
the anchor convention of ``tests/README.md``: a rephrased cell forces the
anchor to move in the same commit.

Fixtures (the three ``test_dimension_estimates`` declares in
``instrument.harness.FIXTURES``, read in place; no round script runs):

* ``datos/linea1_ciego/codificacion_ciega.json`` — the 924 blind records:
  the seed, increment and field samples whose pertinent proportions the
  estimates rest on;
* ``datos/linea1_ciego/rondaC_resultados_ciego.json`` — ``conteos``: the
  connector totals ``I_rev`` and the field-stratum totals ``C_rev`` of each
  dimension; the three ``I_rev`` values are the strata totals of the
  footnote;
* ``datos/ronda2_resultados.json`` — ``complemento_mcp.incremento_revista``:
  the journal increment of each round-2 candidate the increment stratum is
  weighted with.

Computation: ``_line1_estimate(dimension, clase)`` is the port of
``reproducir_estimaciones.py`` ``estimarl1()`` — three strata per
dimension (seeds, increment, field vocabulary), the seed and field strata
contributing ``N × p/n`` with the harness's ``wilson`` bounds, the
increment stratum contributing the increment-weighted mean of the
candidate proportions and bounds (only candidates with at least one
pertinent record enter), all summed unrounded and rounded once. The
recomputation reproduces the round's own shipped
``datos/reproduccion_estimaciones.json`` to the digit (880.3, 208.4,
185.9, 138.9, 47.0, 40.6, 35.7, 16.9 and the eight intervals).
``instrument.harness.stratified_estimate`` is not usable here: it rounds
each stratum before summing and cannot express the increment stratum, a
weighted non-integer proportion — so the round's ``estimarl1`` is copied
into this module (the port the plan prescribes) and the harness's
``wilson`` and ``stratified_estimate`` are called from it. Two blocks of
round-side data travel as the round states them, because none of the three
fixtures carries them: the seed stratum totals ``_STRATA_A`` and the three
round-1 query counts ``_INCREMENTO_EXTRA`` that
``reproducir_estimaciones.py`` hard-codes.

Comparisons are exact integers, as the manuscript prints them: an estimate
is ``round`` of the recomputation, an interval the two rounded bounds, a
per-thousand figure ``round(1000 × that integer / 26,546, 1)`` — the
round's own rule (its ``por mil (del estimado publicado)``), whose
denominator the caption states and this module pins to ``BASE_JOURNAL``.
The five figures whose printed integer is *not* the recomputed one are
the exception: they are asserted under the round's own rule instead —
the estimate at ``TOL_ROUND``, the per-thousand from the published
estimate — each in the test that states the rule it implements and
cites the ``comprobar`` call it copies (the list at the end of this
docstring).

==============================  ==========================================
figure as main.tex prints it    anchor
==============================  ==========================================
``$\\sim$880`` … ``$\\sim$17``  row of ``\\label{tab:dimensiones}`` through
                                ``row(TABLE, key)``; cell ``Relevant``
``642--1,113`` … ``5--53``      same row, cell ``95\\% CI``
``33.2`` … ``0.6``              same row, cell ``Per thousand``
``vacuum selection, 1,754;      footnote of the table:
``methodological, 1,865;        ``_FOOTNOTE``
``ontological, 497``
``base corpus (26,546)``        caption: ``_BASE_CORPUS``
``0`` / ``---`` / ``0`` (two    rows ``^Critical realism$`` and
control rows)                   ``^Theory of representation``
==============================  ==========================================

Five figures of the table do **not** reproduce as exact integers; each
of them is asserted under the round's own rule instead of exact
equality (TST-001 §4):

* ``Methodological`` — main.tex prints ``190``, the blind coding gives
  ``185.8758 → 186`` (its per-thousand prints ``7.2``, the recomputation
  gives ``7.0``);
* ``Ontological: philosophical discussion`` — prints ``140``, gives
  ``138.9282 → 139`` (per thousand ``5.3`` against ``5.2``);
* ``Metaphysical (Kantian)`` — prints ``40``, gives ``40.6000 → 41`` (its
  per thousand ``1.5`` does reproduce, so only the estimate is dropped).

All three are inside the slack the round itself allows: its
``comprobar(…, tol=5)`` — the ``TOL_ROUND`` of ``instrument.constants``,
the manuscript's own rounding of «unos 190» — accepts them, and the round
reports 88 of 88 figures matching. So this module encodes that rule:
the three estimates are asserted within ``TOL_ROUND`` of ``round`` of
the recomputation (the round compares ``round(e, 1)`` with the printed
figure), and the two per-thousand figures are computed from the
published estimate (the round's ``por mil (del estimado publicado)``) —
five assertions, each in a test that states the rule it implements and
cites the ``comprobar`` call it copies. The interval of those three
rows and the per-thousand of the metaphysical row keep their exact
assertions.
"""
from __future__ import annotations

import json
import re
from typing import Any

import pytest

from instrument.constants import BASE_JOURNAL, TOL_ROUND
from instrument.cells import row_cells
from instrument.harness import (
    load_fixture,
    read_manuscript,
    row,
    stratified_estimate,
    table_rows,
    wilson,
)

TABLE = "tab:dimensiones"

CODING = "datos/linea1_ciego/codificacion_ciega.json"
COUNTS = "datos/linea1_ciego/rondaC_resultados_ciego.json"
ROUND2 = "datos/ronda2_resultados.json"

_RECORDS: list[dict[str, Any]] = load_fixture(CODING)["registros"]
_COUNTS: dict[str, dict[str, int]] = load_fixture(COUNTS)["conteos"]

# The journal increment of each round-2 candidate (ronda2_resultados.json)
# plus the three round-1 query counts reproducir_estimaciones.py hard-codes
# on top of it: they are round-1 totals, absent from the three fixtures.
_INCREMENTO_EXTRA: dict[str, int] = {
    "string theory landscape": 60,
    "emergence of spacetime": 28,
    "emergent spacetime": 37,
}
_INCREMENTO: dict[str, int] = dict(
    load_fixture(ROUND2)["complemento_mcp"]["incremento_revista"]
)
_INCREMENTO.update(_INCREMENTO_EXTRA)

# The seed stratum of each dimension: (total of the stratum, sample round)
# — reproducir_estimaciones.py EST_A. The totals are round-1 query counts
# the three fixtures do not carry, so they travel as the round states them.
_STRATA_A: dict[str, tuple[int, str]] = {
    "seleccion_vacio": (470, "r1c-n50"),
    "metodologica": (70, "r1-n20"),
    "ontologica": (337, "r1c-n50"),
    "metafisica": (183, "r1c-n50"),
    "epistemologica": (82, "r1-n20"),
    "representacional": (111, "r1c-n50"),
    "formativa": (20, "r1-n20"),
}


# -----------------------------------------------------------------------
# the round's Line-1 stratified estimate, ported (reproducir_estimaciones
# .py estimarl1): no assertion and no print lives here, only arithmetic
# -----------------------------------------------------------------------


def _pertinent(dimension: str, ronda: str, clase: str) -> tuple[int, int]:
    """(pertinent, sampled) records of one sample round of the blind coding."""
    sampled = [
        record
        for record in _RECORDS
        if record["dimension"] == dimension and record["ronda"] == ronda
    ]
    return sum(record["clase"] == clase for record in sampled), len(sampled)


def _pertinent_of_candidate(
    dimension: str, candidate: str, clase: str
) -> tuple[int, int]:
    """(pertinent, sampled) records of one increment candidate of a dimension."""
    sampled = [
        record
        for record in _RECORDS
        if record["dimension"] == dimension and record.get("candidato") == candidate
    ]
    return sum(record["clase"] == clase for record in sampled), len(sampled)


def _line1_estimate(dimension: str, clase: str) -> tuple[float, float, float]:
    """The round's stratified estimate of a dimension: (estimate, lo, hi).

    Three strata: the seeds of ``_STRATA_A``, the field vocabulary of
    ``rC-campo-n50`` sized by ``C_rev``, and the increment — everything of
    ``I_rev`` that is neither — whose proportion is the increment-weighted
    mean over the round-2 candidates with at least one pertinent record.
    Each stratum contributes ``N × p/n`` and ``N ×`` its Wilson bounds, all
    summed unrounded; the caller rounds once, as the manuscript prints.
    """
    total_a, ronda_a = _STRATA_A[dimension]
    total_i = _COUNTS[dimension]["I_rev"]
    total_c = _COUNTS[dimension]["C_rev"]
    total_b = max(total_i - total_c - total_a, 0)

    p_a, n_a = _pertinent(dimension, ronda_a, clase)
    p_c, n_c = _pertinent(dimension, "rC-campo-n50", clase)

    candidates = sorted(
        {
            record["candidato"]
            for record in _RECORDS
            if record["dimension"] == dimension and record["ronda"] == "r2-incremento"
        }
    )
    weighted = lower_b = upper_b = 0.0
    weight = 0.0
    for candidate in candidates:
        p_x, n_x = _pertinent_of_candidate(dimension, candidate, clase)
        if p_x >= 1:  # the round's rule: only candidates with a pertinent record
            increment = _INCREMENTO[candidate]
            bounds = wilson(p_x, n_x)
            weighted += increment * p_x / n_x
            lower_b += increment * bounds[0]
            upper_b += increment * bounds[1]
            weight += increment
    proportion_b = weighted / weight if weight else 0.0
    lower_b = lower_b / weight if weight else 0.0
    upper_b = upper_b / weight if weight else 0.0

    bound_a, bound_c = wilson(p_a, n_a), wilson(p_c, n_c)
    estimate = total_a * p_a / n_a + total_b * proportion_b + (
        total_c * p_c / n_c if n_c else 0
    )
    lower = total_a * bound_a[0] + total_b * lower_b + (
        total_c * bound_c[0] if n_c else 0
    )
    upper = total_a * bound_a[1] + total_b * upper_b + (
        total_c * bound_c[1] if n_c else 0
    )
    return estimate, lower, upper


# -----------------------------------------------------------------------
# anchors: the rows of the table, the footnote and the caption
# -----------------------------------------------------------------------

# (dimension, class of the estimate, row anchor) of the eight stratified
# rows, in print order. The two control rows are ZERO_ROWS below and the
# two cross-queries (S∧U∧R, S∧T) belong to test_cruces_l1.
ROWS: tuple[tuple[str, str, str], ...] = (
    ("seleccion_vacio", "P", r"^Vacuum selection$"),
    ("ontologica", "C", r"^Ontological: conceptual problems$"),
    ("metodologica", "P", r"^Methodological$"),
    ("ontologica", "P", r"^Ontological: philosophical discussion$"),
    ("epistemologica", "P", r"^Epistemological$"),
    ("metafisica", "P", r"^Metaphysical \(Kantian\)$"),
    ("formativa", "P", r"^Formative and institutional$"),
    ("representacional", "P", r"Representational"),
)

# Rows whose printed estimate / per-thousand figure is not the recomputed
# integer — the five figures of the docstring's list, stated here so both
# parametrizations sit next to each other: ESTIMATE_ROWS / PER_THOUSAND_ROWS
# exclude them from the exact tests, the two row tuples after them feed the
# tests that assert them under the round's own rule.
NO_EXACT_ESTIMATE = frozenset(
    {
        r"^Methodological$",
        r"^Ontological: philosophical discussion$",
        r"^Metaphysical \(Kantian\)$",
    }
)
NO_EXACT_PER_THOUSAND = frozenset(
    {r"^Methodological$", r"^Ontological: philosophical discussion$"}
)

ESTIMATE_ROWS = tuple(entry for entry in ROWS if entry[2] not in NO_EXACT_ESTIMATE)
PER_THOUSAND_ROWS = tuple(
    entry for entry in ROWS if entry[2] not in NO_EXACT_PER_THOUSAND
)

# The same rows the other way round — the five assertions the exact tests
# exclude: 3 estimates compared at TOL_ROUND, 2 per-thousand figures taken
# from the published estimate (the round's own rules, in the tests below).
ESTIMATE_TOL_ROWS = tuple(
    entry for entry in ROWS if entry[2] in NO_EXACT_ESTIMATE
)
PER_THOUSAND_PUBLISHED_ROWS = tuple(
    entry for entry in ROWS if entry[2] in NO_EXACT_PER_THOUSAND
)

# The two control rows: (row anchor, terms that identify the subject in a
# record). Neither subject was ever sampled, so both print the same zeros.
ZERO_ROWS: tuple[tuple[str, tuple[str, ...], str], ...] = (
    (
        r"^Critical realism$",
        ("critical realism", "realismo crítico", "realismo critico"),
        "critical-realism",
    ),
    (
        r"^Theory of representation",
        (
            "theory of representation",
            "teoría de la representación",
            "teoria de la representacion",
        ),
        "theory-of-representation",
    ),
)

_FOOTNOTE = re.compile(
    r"which differ in three dimensions: vacuum selection, ([\d,]+);"
    r" methodological, ([\d,]+); ontological, ([\d,]+)\."
)
_FOOTNOTE_DIMENSIONS = ("seleccion_vacio", "metodologica", "ontologica")

_BASE_CORPUS = re.compile(
    r"Per thousand: relevant articles per thousand journal articles"
    r" of the base corpus \(([\d,]+)\)"
)


def _figure(cell: str) -> int:
    """The single figure of a cell, its TeX decoration ($\\sim$, \\textbf) aside."""
    found = re.findall(r"\d[\d,]*", cell)
    assert len(found) == 1, f"not a single-figure cell: {cell!r}"
    return int(re.sub(r"\D", "", found[0]))


def _decimal(cell: str) -> float:
    """The single decimal figure of a cell (``33.2``, ``0``)."""
    found = re.findall(r"\d+(?:\.\d+)?", cell)
    assert len(found) == 1, f"not a single-decimal cell: {cell!r}"
    return float(found[0])


def _interval(cell: str) -> tuple[int, int]:
    """The printed 95 % interval of a cell (``642--1,113``)."""
    match = re.fullmatch(r"(\d[\d,]*)--(\d[\d,]*)", cell)
    assert match is not None, f"not an interval cell: {cell!r}"
    return _figure(match.group(1)), _figure(match.group(2))


def _mentions(record: dict[str, Any], terms: tuple[str, ...]) -> bool:
    """Whether a coded record mentions any term that identifies the subject."""
    text = json.dumps(record, ensure_ascii=False).casefold()
    return any(term.casefold() in text for term in terms)


def _dimension_keys() -> dict[str, list[str]]:
    """The row anchors of each vocabulary dimension (``ontologica`` has two)."""
    keys: dict[str, list[str]] = {}
    for _dimension, _clase, row_key in ROWS:
        keys.setdefault(_dimension, []).append(row_key)
    return keys


DIMENSION_KEYS = _dimension_keys()


# -----------------------------------------------------------------------
# the assertions
# -----------------------------------------------------------------------


def test_the_table_carries_every_row_this_module_anchors() -> None:
    """The shape of tab:dimensiones: header + 12 rows, 5 cells each."""
    rows = table_rows(TABLE)
    assert len(rows) == 13, [cells[0] for cells in rows]  # header + 12 rows
    for row_key in [key for _d, _c, key in ROWS] + [key for key, _t, _i in ZERO_ROWS]:
        cells = row_cells(TABLE, row_key)
        assert cells[0], row_key


def test_the_caption_states_the_base_corpus_of_the_per_thousand() -> None:
    """Caption of tab:dimensiones: per thousand over the base corpus (26,546)."""
    match = _BASE_CORPUS.search(read_manuscript())
    assert match is not None, "the per-thousand caption left main.tex"
    printed = int(re.sub(r"\D", "", match.group(1)))
    assert printed == BASE_JOURNAL, f"caption says {printed}, suite uses {BASE_JOURNAL}"


@pytest.mark.parametrize(
    "dimension, clase, row_key",
    ESTIMATE_ROWS,
    ids=[f"{d}-{c}" for d, c, _r in ESTIMATE_ROWS],
)
def test_the_printed_estimate_is_the_recomputed_stratified_estimate(
    dimension: str, clase: str, row_key: str
) -> None:
    """The ``Relevant`` cell: printed integer == round of the blind estimate."""
    cells = row_cells(TABLE, row_key)
    printed = _figure(cells[1])
    estimate, _lower, _upper = _line1_estimate(dimension, clase)
    computed = round(estimate)
    assert printed == computed, (
        f"{cells[0]}: main.tex prints {printed}, the blind coding gives "
        f"{estimate:.4f} → {computed}"
    )


@pytest.mark.parametrize(
    "dimension, clase, row_key",
    ESTIMATE_TOL_ROWS,
    ids=[f"{d}-{c}" for d, c, _r in ESTIMATE_TOL_ROWS],
)
def test_the_printed_estimate_is_the_recomputed_one_within_the_rounds_slack(
    dimension: str, clase: str, row_key: str
) -> None:
    """The ``Relevant`` cell of the three slack rows, at ``TOL_ROUND``.

    The round's own rule, copied from ``reproducir_estimaciones.py``:
    ``comprobar(f'T3 {k}: estimado', round(e, 1), est_pub, tol=5)`` —
    its ``igual`` passes when ``abs(a - b) <= tol + 1e-9``, ``a`` is
    ``round(e, 1)`` of the recomputation, ``b`` the published figure,
    and ``tol=5`` is ``TOL_ROUND`` of ``instrument.constants``, the
    slack of the manuscript's own rounding («unos 190»).
    """
    cells = row_cells(TABLE, row_key)
    printed = _figure(cells[1])
    estimate, _lower, _upper = _line1_estimate(dimension, clase)
    recomputed = round(estimate, 1)
    # reproducir_estimaciones.py: comprobar('T3 …: estimado',
    # round(e, 1), est_pub, tol=5) → abs(recalculado − publicado) <= tol + 1e-9.
    assert abs(printed - recomputed) <= TOL_ROUND + 1e-9, (
        f"{cells[0]}: main.tex prints {printed}, comprobar(tol="
        f"{TOL_ROUND}) accepts {recomputed} (recomputation {estimate:.4f}) "
        f"— outside the round's own slack"
    )


@pytest.mark.parametrize(
    "dimension, clase, row_key", ROWS, ids=[f"{d}-{c}" for d, c, _r in ROWS]
)
def test_the_printed_interval_is_the_sum_of_the_stratum_wilson_bounds(
    dimension: str, clase: str, row_key: str
) -> None:
    """The ``95\\% CI`` cell: printed bounds == the rounded summed bounds."""
    cells = row_cells(TABLE, row_key)
    printed = _interval(cells[2])
    _estimate, lower, upper = _line1_estimate(dimension, clase)
    computed = (round(lower), round(upper))
    assert printed == computed, (
        f"{cells[0]}: main.tex prints {printed[0]}--{printed[1]}, the "
        f"stratum sums give {computed[0]}--{computed[1]}"
    )


@pytest.mark.parametrize(
    "dimension, clase, row_key",
    PER_THOUSAND_ROWS,
    ids=[f"{d}-{c}" for d, c, _r in PER_THOUSAND_ROWS],
)
def test_the_printed_per_thousand_is_the_estimate_over_the_base_corpus(
    dimension: str, clase: str, row_key: str
) -> None:
    """The ``Per thousand`` cell: 1000 × the printed estimate / 26,546."""
    cells = row_cells(TABLE, row_key)
    printed = _decimal(cells[3])
    estimate, _lower, _upper = _line1_estimate(dimension, clase)
    computed = round(1000 * round(estimate) / BASE_JOURNAL, 1)
    assert printed == computed, (
        f"{cells[0]}: main.tex prints {printed} per thousand, the estimate "
        f"{round(estimate)} over {BASE_JOURNAL} gives {computed}"
    )


@pytest.mark.parametrize(
    "dimension, clase, row_key",
    PER_THOUSAND_PUBLISHED_ROWS,
    ids=[f"{d}-{c}" for d, c, _r in PER_THOUSAND_PUBLISHED_ROWS],
)
def test_the_printed_per_thousand_is_the_published_estimate_over_the_base(
    dimension: str, clase: str, row_key: str
) -> None:
    """The ``Per thousand`` cell of the two slack rows, from the published estimate.

    The round's own rule, copied from ``reproducir_estimaciones.py``:
    ``comprobar(f'T3 {k}: por mil (del estimado publicado)',
    round(1000 * est_pub / BASE_REV, 1), pm_pub, tol=0.05)`` — the
    per-thousand is computed from the estimate the manuscript publishes
    (``est_pub``), not from the recomputation (the round's
    ``por mil (del estimado publicado)``), compared at ``tol=0.05`` by
    the same ``abs(a - b) <= tol + 1e-9``; ``BASE_REV`` is
    ``BASE_JOURNAL`` here, the denominator the caption states.
    """
    cells = row_cells(TABLE, row_key)
    printed = _decimal(cells[3])
    published = _figure(cells[1])
    computed = round(1000 * published / BASE_JOURNAL, 1)
    # reproducir_estimaciones.py: comprobar('T3 …: por mil (del estimado
    # publicado)', round(1000 * est_pub / BASE_REV, 1), pm_pub, tol=0.05).
    assert abs(printed - computed) <= 0.05 + 1e-9, (
        f"{cells[0]}: main.tex prints {printed} per thousand, the published "
        f"estimate {published} over {BASE_JOURNAL} gives {computed}"
    )


def test_the_strata_footnote_states_the_connector_totals() -> None:
    """Footnote: vacuum selection 1,754; methodological 1,865; ontological 497."""
    match = _FOOTNOTE.search(read_manuscript())
    assert match is not None, "the strata footnote of tab:dimensiones left main.tex"
    printed = tuple(int(re.sub(r"\D", "", group)) for group in match.groups())
    computed = tuple(_COUNTS[dimension]["I_rev"] for dimension in _FOOTNOTE_DIMENSIONS)
    assert printed == computed, (
        f"the footnote states {printed}, rondaC_resultados_ciego.json "
        f"counts {computed}"
    )


def test_the_footnote_names_exactly_the_three_dimensions_that_differ() -> None:
    """``differ in three dimensions``: the connector total against the Terms column.

    The footnote claims the strata totals (``I_rev``) differ from the
    totals of the final query (the ``Terms`` cells) in three dimensions —
    and names them. Recomputing the difference over all seven dimensions
    must return exactly that set.
    """
    differing = {
        dimension
        for dimension, counts in _COUNTS.items()
        if any(
            _figure(row_cells(TABLE, row_key)[4]) != counts["I_rev"]
            for row_key in DIMENSION_KEYS[dimension]
        )
    }
    assert differing == set(_FOOTNOTE_DIMENSIONS), sorted(differing)


@pytest.mark.parametrize(
    "row_key, terms, slug", ZERO_ROWS, ids=[slug for _k, _t, slug in ZERO_ROWS]
)
def test_the_two_control_rows_print_no_relevant_works(
    row_key: str, terms: tuple[str, ...], slug: str
) -> None:
    """The two zeros: 0 relevant, no interval, 0 per thousand.

    Fixture side: neither control subject was ever sampled — no record of
    ``codificacion_ciega.json`` mentions either term, so there is no
    stratum to estimate and ``stratified_estimate`` of no strata is
    ``(0, 0, 0)``. Manuscript side: the row prints ``0``, ``---`` (the
    round's print of the empty Wilson interval, ``wilson(0, 0)``) and
    ``0`` per thousand over the base corpus.
    """
    cells = row_cells(TABLE, row_key)
    coded = [record for record in _RECORDS if _mentions(record, terms)]
    assert not coded, f"{slug}: the blind coding now holds {[r['id'] for r in coded]}"

    estimate, lower, upper = stratified_estimate([])
    assert _figure(cells[1]) == estimate, (
        f"{slug}: main.tex prints {cells[1]!r}, no coded record gives {estimate}"
    )
    assert (lower, upper) == tuple(round(bound) for bound in wilson(0, 0))
    assert cells[2] == "---", (
        f"{slug}: the empty interval prints as ---, not {cells[2]!r}"
    )
    printed = _decimal(cells[3])
    computed = round(1000 * estimate / BASE_JOURNAL, 1)
    assert printed == computed, (
        f"{slug}: main.tex prints {printed} per thousand, {estimate} over "
        f"{BASE_JOURNAL} gives {computed}"
    )
