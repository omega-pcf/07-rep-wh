r"""Backs Table ``tab:relaciones``: the ten Line-2 estimates of §4.2 with
their 95 % Wilson intervals, the census row, the zeros of the objects that
join Weil's columns, the Hilbert--Pólya count and the ``4 of 803`` row
(TST-001 §6.2).

The manuscript prints, per relation, an estimate over the strata ``S`` and
black holes with blind coding and the sum of the two Wilson intervals — or
the word ``census`` for the methods that relate entire theories, whose
corpus was coded in full. The objects with no physics article in a journal
print ``0`` and ``---``; the Hilbert--Pólya row counts all of OpenAlex;
the limits row prints the sample counts ``4 of 803``. This module
recomputes every one of those figures from the round's shipped JSON and
asserts it against the cell (or sentence) the manuscript prints it in, so
a rephrased row or a changed figure fails here.

Fixtures (paths relative to ``tests/fixtures``, read in place through
``load_fixture``; no round script runs):

* ``datos/linea2/registro/lista_muestras.json`` — the journal corpus of
  each stratum (``total_revista`` of the entries without ``ronda``) and,
  for the noncommutative-geometry increment, the ``verificacion_ciega_r1``
  entries;
* ``datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json`` — the
  blind samples whose ``clase == "R"`` records are the pertinent ones;
* ``datos/linea2/registro/codif_sec20_2026-11-01.json`` — the recoded
  sample of section 20, which replaces that sample (the round's rule) and
  so feeds the ``803``;
* ``datos/linea2/registro/codif_lote_6.json`` — the increment of
  noncommutative geometry (lote 6), which the estimate adds and which also
  feeds the ``803``;
* ``datos/linea2/registro/codif_metodos_teorias_2026-11-01.json`` — the
  census of the methods that relate theories (``conjunto == "C"`` minus
  the duplicate ``W4234532314``): the ``17`` and the census part of the
  ``803``;
* ``datos/linea2/l2_separaciones_precisas.json`` — the per-term journal
  counts behind the ``$\Fun$``, real-multiplication and Lawvere zeros
  (``formato: [revista, todos]``, first element the journal count);
* ``datos/linea2/l2_amplitudes_periodos_r1.json`` — the per-term journal
  counts behind the Bost--Connes and cosmic-Galois zeros. **This is the
  one fixture ``instrument.harness.FIXTURES`` does not declare** (the
  harness is not this module's to edit): it is the only shipped file that
  carries those two counts, and ``tests/test_contract.py`` checks that
  every *declared* fixture resolves, not that every read fixture is
  declared;
* ``datos/linea2/registro/definicion_consultas_l2.json`` and
  ``datos/linea2/registro/consultas_openalex_l2_2026-10-30.json`` — the
  Hilbert--Pólya counts (38 journals / 866 of all types), cross-checked
  against each other and against the §4.2 sentence.

Computation: per relation, ``stratified_estimate`` of
``instrument.harness`` over ``(total_revista, pertinent, n)`` per stratum
the registry holds — ``round(N * p / n)`` and the two rounded Wilson
bounds (``Z = 1.96``) — summed over ``S`` and black holes, plus the lote-6
increment for noncommutative geometry and, for the methods, the census
(count in all three positions). ``4 of 803`` counts the ``clase == "R"``
records over every recoded sample, lote 6 and the census. The zeros are
the shipped per-term journal counts. Comparisons are exact integers, as
printed: the round's ``comprobar(..., tol=0)`` for table T4 reports zero
mismatches, and this module re-expresses that check against ``main.tex``.

Anchors: the cells of every row of ``\\label{tab:relaciones}`` through
``instrument.harness.table_rows`` / ``row``, plus the two sentences the
table's numbers echo — ``in all of OpenAlex, 866 records of all types
name it in the title or abstract, of which only 38 are journal articles``
(§4.2) and ``use predominates as a technique
(19 of 26 works in the sample)`` (§CQ4, which README assigns to this
module). §PC8's circularity claim prints no figure (``none invokes
circularity``), so the anchor convention has nothing to parse and this
module does not assert it.

Local helpers (the harness does not export them): ``_norm``, the round's
``norm()`` for the ``separacion`` / ``uso`` fields, and ``_of_cell``,
which reads the ``4 of 803`` cell — a shape only this module anchors on.
The estimate and the interval cells are parsed by
``instrument.cells.estimate_cell`` / ``interval_cell`` (the pair
``test_cruces_l1`` parses the same way), which raise ``ValueError`` on a
cell of the wrong shape and never assert.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Any

import pytest

from instrument.cells import estimate_cell as _estimate_cell
from instrument.cells import interval_cell as _interval_cell
from instrument.registry import SAMPLES, TOTALS, strata
from instrument.harness import (
    load_fixture,
    read_manuscript,
    row,
    stratified_estimate,
    table_rows,
)

TABLE = "tab:relaciones"

# Fixtures, all relative to tests/fixtures; every path is
# declared in instrument.harness.FIXTURES (see the module docstring).
TOTALS_REL = "datos/linea2/registro/lista_muestras.json"
CODING_REL = "datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json"
SEC20_REL = "datos/linea2/registro/codif_sec20_2026-11-01.json"
LOTE6_REL = "datos/linea2/registro/codif_lote_6.json"
METODOS_REL = "datos/linea2/registro/codif_metodos_teorias_2026-11-01.json"
SEPARACIONES_REL = "datos/linea2/l2_separaciones_precisas.json"
PER_TERM_R1_REL = "datos/linea2/l2_amplitudes_periodos_r1.json"
DEFINICION_REL = "datos/linea2/registro/definicion_consultas_l2.json"
REGISTRY_REL = "datos/linea2/registro/consultas_openalex_l2_2026-10-30.json"

# Anchor grammar: the estimate optionally carries `$\sim$`, the interval is
# `lo--hi`, the limits row prints `4 of 803`, and the two §-sentences keep
# their figures between fixed words. Figures here are plain integers —
# the estimate and interval cells are parsed by instrument.cells, the
# `4 of 803` cell by `_of_cell` below.
_OF = re.compile(r"(\d+) of (\d+)")
_HP_SENTENCE = re.compile(
    r"in all of OpenAlex, (\d+) records of all types"
    r" name it in the title or abstract, of which only (\d+) are journal articles"
)
_PC4_SENTENCE = re.compile(
    r"use predominates as a technique \((\d+) of (\d+) works in the sample\)"
)


def _norm(value: Any) -> str:
    """The round's ``norm()``: case- and accent-insensitive comparison key."""
    return (
        unicodedata.normalize("NFKD", str(value).strip().lower())
        .encode("ascii", "ignore")
        .decode()
    )


def _of_cell(cell: str) -> tuple[int, int]:
    """The limits row's cell: ``4 of 803`` -> (4, 803)."""
    match = _OF.fullmatch(cell)
    if match is None:
        raise ValueError(f"not a `n of m` cell of {TABLE}: {cell!r}")
    return int(match.group(1)), int(match.group(2))


def _norm_rel(relative: str) -> Any:
    """Load one shipped JSON of the fixture tree (see the list above)."""
    return load_fixture(relative)


_LISTA = _norm_rel(TOTALS_REL)
_CODING = _norm_rel(CODING_REL)
_SEC20 = _norm_rel(SEC20_REL)
_LOTE6 = _norm_rel(LOTE6_REL)
_METODOS = _norm_rel(METODOS_REL)

# The census of the methods that relate theories: set C without the
# duplicate the round drops — 17 pertinent of 29 records.
_CENSO = [
    record
    for record in _METODOS
    if record["conjunto"] == "C" and record["id"] != "W4234532314"
]


_SEPARACIONES = _norm_rel(SEPARACIONES_REL)
_PER_TERM_R1 = _norm_rel(PER_TERM_R1_REL)
_DEFINICION = _norm_rel(DEFINICION_REL)
_REGISTRY = _norm_rel(REGISTRY_REL)


def _gnc_increment() -> list[tuple[int, int, int]]:
    """The lote-6 increment of noncommutative geometry, as the round adds it."""
    strata: list[tuple[int, int, int]] = []
    for entry in _LISTA:
        if entry.get("ronda") == "verificacion_ciega_r1" and (
            entry["item"] == "rel:gnc_F1"
        ):
            records = [
                record
                for record in _LOTE6
                if record["item"] == "rel:gnc_F1"
                and record["estrato"] == entry["estrato"]
            ]
            strata.append(
                (
                    entry["total_revista"],
                    sum(record["clase"] == "R" for record in records),
                    len(records),
                )
            )
    return strata


def _estimate(item: str) -> tuple[int, int, int]:
    """The table's estimate and summed Wilson bounds of a relation.

    The census row is the count in all three positions (the round's
    ``estrato(None, censo, censo=True)``); every other relation is the
    stratified estimate over its strata, plus the lote-6 increment for
    noncommutative geometry.
    """
    if item == "rel:metodos_teorias":
        pertinent = sum(record["clase"] == "R" for record in _CENSO)
        return stratified_estimate([(None, pertinent, None)])
    rows = strata(item)
    if item == "rel:gnc_F1":
        rows += _gnc_increment()
    return stratified_estimate(rows)


def _relation_class_records() -> list[dict[str, Any]]:
    """Every ``clase == "R"`` record behind ``4 of 803``.

    The blind samples (section 20 recoded), the lote-6 increment and the
    census — the round's ``Rm`` of the PC7 check.
    """
    return (
        [
            record
            for records in SAMPLES.values()
            for record in records
            if record["clase"] == "R"
        ]
        + [record for record in _LOTE6 if record["clase"] == "R"]
        + [record for record in _CENSO if record["clase"] == "R"]
    )


def _hilbert_polya() -> tuple[int, int]:
    """The Hilbert--Pólya counts: (journals, all types) of the discussion."""
    counts = _DEFINICION["consultas_discusion"]["hilbert_polya"]
    return int(counts["total_revista"]), int(counts["total_todos"])


def _hilbert_polya_registry() -> tuple[int, int]:
    """The same counts as the query registry recorded them, as a cross-check."""
    journals = all_types = 0
    for query in _REGISTRY["consultas"]:
        if query["id"] == "disc:hilbert_polya":
            if query["solo_revista"]:
                journals = int(query["total"])
            else:
                all_types = int(query["total"])
    return journals, all_types


def _journal_count(source: str, term: str) -> int:
    """The journal count of one absent object's cross-query term."""
    if source == "separaciones":
        counts = _SEPARACIONES["conteos"]
    else:
        counts = _PER_TERM_R1["conteos_por_termino_[revista,todos]"]
    return int(counts[term][0])  # formato: [revista, todos]


# The data rows of tab:relaciones, in print order (group headers carry no
# `&` and are dropped by table_rows). The structural test pins them, so a
# rephrased or reordered row fails here first.
EXPECTED_ROWS: tuple[str, ...] = (
    "Random matrices and matrix models",
    "Automorphic forms, modular forms, and Langlands",
    "Noncommutative geometry",
    "Amplitudes and periods ($p$-adic, moonshine, polylogarithms)",
    "Zeta and $L$-functions",
    "Categories and toposes",
    "Primes",
    "Methods that relate theories (forcing, toposes, Morita, homological mirror symmetry)",
    "Golden ratio",
    r"$\Fun$ (in physics)",
    "Real multiplication",
    "Bost--Connes system",
    "Cosmic Galois group",
    "Hilbert--Pólya conjecture (in all of OpenAlex)",
    "Proved separations, mentioned",
    "Separations invoked as a limit (CQ7)",
    "Lawvere's fixed point",
)

# The sampled relations with a numeric interval (row key as the regex
# `row()` searches, the round's item key). The census row and the `4 of
# 803` row carry their own tests below, so these nine plus the census are
# the ten Line-2 estimates of table T4.
ESTIMATE_ROWS: tuple[tuple[str, str], ...] = (
    ("Random matrices and matrix models", "rel:matrices_aleatorias"),
    ("Automorphic forms, modular forms, and Langlands", "rel:automorfas_langlands"),
    ("Noncommutative geometry", "rel:gnc_F1"),
    ("Amplitudes and periods", "rel:amplitudes_periodos"),
    ("Zeta and", "rel:zeta_L"),
    ("Categories and toposes", "rel:categorias_topos"),
    ("Primes", "rel:primos"),
    ("Golden ratio", "rel:razon_aurea"),
    ("Proved separations", "rel:separaciones"),
)
_ESTIMATE_IDS = (
    "matrices",
    "automorfas",
    "gnc",
    "amplitudes",
    "zeta",
    "categorias",
    "primos",
    "golden_ratio",
    "separaciones",
)

# The zero rows: the row key as a regex, which shipped file holds the
# per-term journal count, and its key there.
ZERO_ROWS: tuple[tuple[str, str, str], ...] = (
    (r"\\Fun", "separaciones", "F1 sola"),
    ("Real multiplication", "separaciones", "real multiplication"),
    ("Bost--Connes system", "amplitudes_r1", "Bost-Connes"),
    ("Cosmic Galois group", "amplitudes_r1", "cosmic Galois"),
    ("Lawvere's fixed point", "separaciones", "Lawvere fixed point"),
)
_ZERO_IDS = ("f1", "real_multiplication", "bost_connes", "cosic_galois", "lawvere")


def test_the_table_carries_the_expected_rows() -> None:
    """tab:relaciones still holds exactly the 17 rows this module backs."""
    rows = table_rows(TABLE)
    assert rows, f"main.tex lost \\label{{{TABLE}}}"
    header, data = rows[0], rows[1:]
    assert header[:2] == ["Relation", "Estimate"], header
    assert header[2] == r"95\% CI", header
    assert [cells[0] for cells in data] == list(EXPECTED_ROWS), [
        cells[0] for cells in data
    ]


@pytest.mark.parametrize(
    ("label", "item"), ESTIMATE_ROWS, ids=_ESTIMATE_IDS
)
def test_line2_estimate_row(label: str, item: str) -> None:
    """One sampled relation: the estimate and its summed Wilson interval.

    Each figure is parsed out of its cell of ``main.tex`` and asserted
    equal to the value recomputed from the shipped registry and blind
    coding — exact integers, the round's own rounding for table T4.
    """
    cells = row(TABLE, label)
    assert cells is not None, f"{TABLE} has no row matching {label!r}"
    assert len(cells) == 3, cells
    _name, estimate_cell, interval_cell = cells

    estimate, lower, upper = _estimate(item)
    assert _estimate_cell(estimate_cell, TABLE) == estimate, (
        f"{TABLE}: {label!r} prints estimate {estimate_cell!r}, "
        f"recomputed {estimate}"
    )
    assert _interval_cell(interval_cell, TABLE) == (lower, upper), (
        f"{TABLE}: {label!r} prints CI {interval_cell!r}, "
        f"recomputed {lower}--{upper}"
    )


def test_the_census_row_is_the_census_of_the_methods() -> None:
    """The census row: 17 pertinent, printed as `census` instead of a CI.

    A census has no interval — its bounds collapse onto the count, which
    is why the manuscript prints the word; the figure itself is the
    count of pertinent records of set C minus the duplicate.
    """
    label = "Methods that relate theories"
    cells = row(TABLE, label)
    assert cells is not None, f"{TABLE} has no row matching {label!r}"
    assert len(cells) == 3, cells
    _name, estimate_cell, interval_cell = cells

    estimate, lower, upper = _estimate("rel:metodos_teorias")
    assert _estimate_cell(estimate_cell, TABLE) == estimate, (
        f"{TABLE}: census row prints {estimate_cell!r}, recomputed {estimate}"
    )
    assert interval_cell == "census", (
        f"{TABLE}: census row prints CI {interval_cell!r}, expected 'census'"
    )
    assert (lower, upper) == (estimate, estimate), (lower, upper)


@pytest.mark.parametrize(("label", "source", "term"), ZERO_ROWS, ids=_ZERO_IDS)
def test_absent_object_row_is_zero(label: str, source: str, term: str) -> None:
    """A zero row: the printed 0 is the shipped journal count of the term.

    The caption defines the cell — ``0: no physics article in a journal`` —
    so the assertion ties the printed figure to the per-term count of the
    cross-query the round ran for that object, in journals.
    """
    cells = row(TABLE, label)
    assert cells is not None, f"{TABLE} has no row matching {label!r}"
    assert len(cells) == 3, cells
    _name, estimate_cell, interval_cell = cells

    computed = _journal_count(source, term)
    assert _estimate_cell(estimate_cell, TABLE) == computed, (
        f"{TABLE}: {label!r} prints {estimate_cell!r}, the {source} fixture "
        f"counts {computed} journal articles for {term!r}"
    )
    assert interval_cell == "---", (
        f"{TABLE}: {label!r} prints CI {interval_cell!r}, expected '---'"
    )


def test_the_hilbert_polya_row_counts_all_of_openalex() -> None:
    """The Hilbert--Pólya row: 38 journal articles, both shipped sources."""
    label = "Hilbert--Pólya conjecture"
    cells = row(TABLE, label)
    assert cells is not None, f"{TABLE} has no row matching {label!r}"
    assert len(cells) == 3, cells
    _name, estimate_cell, interval_cell = cells

    journals, _all_types = _hilbert_polya()
    registry_journals, _registry_all = _hilbert_polya_registry()
    assert _estimate_cell(estimate_cell, TABLE) == journals == registry_journals, (
        f"{TABLE}: Hilbert--Pólya row prints {estimate_cell!r}, "
        f"the definition fixture recomputes {journals} and the query "
        f"registry {registry_journals}"
    )
    assert interval_cell == "census", (
        f"{TABLE}: Hilbert--Pólya row prints CI {interval_cell!r}, "
        f"expected 'census'"
    )


def test_the_hilbert_polya_sentence_gives_both_counts() -> None:
    """§4.2: 38 journal articles, 866 records of all types."""
    match = _HP_SENTENCE.search(read_manuscript())
    assert match is not None, "the §4.2 Hilbert--Pólya sentence left main.tex"
    all_types, journals = int(match.group(1)), int(match.group(2))

    computed_journals, computed_all = _hilbert_polya()
    assert journals == computed_journals, (
        f"main.tex says {journals} journal articles, recomputed "
        f"{computed_journals}"
    )
    assert all_types == computed_all, (
        f"main.tex says {all_types} records of all types, recomputed "
        f"{computed_all}"
    )


def test_the_limit_row_counts_four_of_803() -> None:
    """The limits row: 4 of the 803 relation-class works invoke a separation."""
    label = "Separations invoked as a limit"
    cells = row(TABLE, label)
    assert cells is not None, f"{TABLE} has no row matching {label!r}"
    assert len(cells) == 3, cells
    _name, estimate_cell, interval_cell = cells

    printed_sep, printed_total = _of_cell(estimate_cell)
    records = _relation_class_records()
    computed_total = len(records)
    computed_sep = sum(
        _norm(record.get("separacion")) == "si" for record in records
    )
    assert printed_total == computed_total, (
        f"{TABLE}: limits row prints {printed_total} relation-class works, "
        f"recomputed {computed_total}"
    )
    assert printed_sep == computed_sep, (
        f"{TABLE}: limits row prints {printed_sep} invoking a separation, "
        f"recomputed {computed_sep}"
    )
    assert interval_cell == "samples", (
        f"{TABLE}: limits row prints CI {interval_cell!r}, expected 'samples'"
    )


def test_zeta_is_mostly_a_technique_in_the_sample() -> None:
    """§CQ4: 19 of the 26 pertinent zeta works use it as a technique."""
    match = _PC4_SENTENCE.search(read_manuscript())
    assert match is not None, "the §CQ4 zeta sentence left main.tex"
    printed_technique, printed_n = int(match.group(1)), int(match.group(2))

    zeta = [
        record
        for estrato in ("S", "BH")
        for record in SAMPLES[("rel:zeta_L", estrato)]
        if record["clase"] == "R"
    ]
    computed_n = len(zeta)
    computed_technique = sum(
        _norm(record.get("uso")) == "tecnica" for record in zeta
    )
    assert printed_n == computed_n, (
        f"main.tex says {printed_n} pertinent zeta works, recomputed "
        f"{computed_n}"
    )
    assert printed_technique == computed_technique, (
        f"main.tex says {printed_technique} use it as a technique, "
        f"recomputed {computed_technique}"
    )
