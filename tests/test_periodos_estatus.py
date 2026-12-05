r"""Backs Table ``tab:periodos`` and the publication-status paragraph of CQ2.

The ``Series by period`` paragraph of §4.1 and the seven-dimension table
it introduces print, per dimension, three per-thousand figures — journal
articles that contain the terms of the dimension per thousand journal
articles of the base corpus of the period — and the change ratio between
the last and the first period. The ``Publication status (CQ2)`` paragraph
then prints the share of records that are journal articles in each of the
seven dimensions, the share of the field as a whole (``26,546 of the
55,094 … 48 %``) and the pair of the ``S∧U∧R`` cross-query. This module
recomputes every one of those figures from the round's shipped JSON and
asserts it against the cell or sentence that prints it in ``main.tex`` —
the anchor convention of ``tests/README.md``: a rephrased cell forces the
anchor to move in the same commit.

Fixtures (the four this module declares in ``MY_FIXTURES``, all of them in
``instrument.harness.FIXTURES`` so ``tests/test_contract.py`` proves they
resolve; read in place, no round script runs):

* ``datos/linea1_ciego/series_periodos_metodo.json`` — ``periodos`` (the
  three period labels), ``base`` (the journal articles of the base corpus
  per period: 6,601 / 7,562 / 6,956) and, per dimension, one list in the
  ``formato`` the file states, ``[total, 2000-2009, 2010-2019,
  2020-2026]`` — the raw counts every per-thousand figure and every change
  ratio of the table comes from;
* ``datos/linea1_ciego/final_series_lugares_ciego.json`` —
  ``totales_revista_todos``: the ``[journal, all]`` records of each
  dimension and of ``base`` (26,546 / 55,094), the counts the status
  percentages come from;
* ``datos/ronda1_resultados.json`` — the round-1 ``base revista`` /
  ``base todos`` query totals (26,546 / 55,094, fecha 2026-10-30): the two
  counts the CQ2 share sentence prints. Finding F4 of the port plan: the
  Line-1 registry ``consultas_openalex.json`` carries the older snapshot
  (26,543 / 55,067) and is deliberately **not** read here;
* ``datos/pc1_final.json`` — ``conteos.S_U_R`` (38 journal / 385 all),
  the pair the CQ2 ``S∧U∧R`` status sentence counts.

Computation, as ``reproducir_estimaciones.py`` (delivered corpus, RND-001) computes it in
its §``Tabla de periodos y estatus de publicación``:

* per thousand of a period: ``round(1000 × count / base_of_period, 1)``;
* change of a dimension: the ratio of the two **unrounded** per-thousand
  figures, ``round(last / first, 2)`` for the representational row and
  ``round(last / first, 1)`` for the other six (its printed ``×1.05``
  would otherwise print ``×1.0``). Neither alternative reproduces the
  table: the ratio of the raw counts gives the ontological row ``222/95 =
  2.3`` against the printed ``×2.2``, and the ratio of the printed cells
  gives the epistemological row ``6.0 / 2.0 = 3.0`` against ``×3.1``;
* status percentage of a dimension: ``round(100 × journal / all)``.

Comparison: the round's own rule for this section — every ``comprobar``
call of §periodos/§estatus uses its default ``tol=0``, whose ``igual``
passes when ``abs(a - b) <= tol + 1e-9``. Each assertion below therefore
compares the printed figure with the recomputed one at ``1e-9`` (the
round's shipped ``datos/reproduccion_estimaciones.json`` records the same
fifteen figures matching: seven period rows, seven status shares and the
corpus share).

==============================  ==========================================
figure as main.tex prints it    anchor
==============================  ==========================================
``6,601`` ``7,562`` ``6,956``   ``\\label{tab:periodos}`` row
                                ``^Base corpus \\(journal articles\\)$``
``73.8`` … ``15.2``             the seven dimension rows, cells
                                ``2000--2009`` / ``2010--2019`` /
                                ``2020--2026``
``$\times$1.2`` … ``$\times$1.05``  same rows, cell ``Change``
``$\times$2.2`` ``$\times$1.7``     the ``Series by period`` paragraph
``($\times$1.05)``
``the first triples … doubles`` the same paragraph (qualitative claims)
``44\%`` … ``17\%``             the ``Publication status (CQ2)``
                                enumeration sentence
``26,546 of the 55,094 … 48\%`` the CQ2 share sentence
``of 385 records only 38``      the CQ2 ``S∧U∧R`` sentence
==============================  ==========================================
"""
from __future__ import annotations

import re
from typing import Callable

import pytest

from instrument.constants import BASE_ALL, BASE_JOURNAL, EQUALITY_EPS
from instrument.cells import row_cells
from instrument.harness import (
    FIXTURES,
    load_fixture,
    read_manuscript,
    row,
    table_rows,
)

TABLE = "tab:periodos"

SERIES = "datos/linea1_ciego/series_periodos_metodo.json"
PLACES = "datos/linea1_ciego/final_series_lugares_ciego.json"
RONDA1 = "datos/ronda1_resultados.json"
PC1 = "datos/pc1_final.json"

# The four shipped JSON this module reads in place (all declared in
# instrument.harness.FIXTURES, so tests/test_contract.py proves they
# resolve; test_this_module_reads_only_declared_fixtures proves the
# dependency runs the other way too).
MY_FIXTURES: tuple[str, ...] = (SERIES, PLACES, RONDA1, PC1)

_SERIES: dict = load_fixture(SERIES)
_BASE_PERIODS: list[int] = _SERIES["base"]
_TOTALES: dict[str, list[int]] = load_fixture(PLACES)["totales_revista_todos"]
_RONDA1: dict = load_fixture(RONDA1)
_PC1: dict = load_fixture(PC1)

# The seven dimension rows of tab:periodos: (fixture key, row anchor).
# The fixture's keys are the Spanish vocabulary names, the table prints
# the English translation of §4.1.
DIMS: tuple[tuple[str, str], ...] = (
    ("seleccion_vacio", r"^Vacuum selection$"),
    ("ontologica", r"^Ontological$"),
    ("metodologica", r"^Methodological$"),
    ("epistemologica", r"^Epistemological$"),
    ("metafisica", r"^Metaphysical$"),
    ("formativa", r"^Formative$"),
    ("representacional", r"^Representational$"),
)
ROW_KEYS: dict[str, str] = dict(DIMS)

# The round's own comparison rule for §periodos and §estatus:
# reproducir_estimaciones.py calls comprobar() with its default tol=0 for
# every figure this module asserts —
#   comprobar(f'Periodos {d}: por mil y cambio', pm + [round(cambio, …)], pub)
#   comprobar(f'Estatus {d}: % en revista', round(100 * TOT[d][0] / TOT[d][1]), pub)
#   comprobar('Estatus corpus base: % en revista', round(100 * …), 48)
# and its igual() passes when abs(a - b) <= tol + 1e-9, i.e. equality
# within 1e-9 here (its shipped reproduccion_estimaciones.json: coincide).

# -----------------------------------------------------------------------
# anchors of the prose (main.tex keeps every figure of this module in two
# paragraphs and three sentences; each regex below is scoped to one of
# them so a figure of another section can never satisfy it)
# -----------------------------------------------------------------------
_SERIES_HEADER = r"\paragraph{Series by period.}"
_STATUS_HEADER = r"\paragraph{Publication status (CQ2).}"

_FOUNDRY_GROWTH = re.compile(
    r"The foundational dimensions grow---the ontological"
    r" \$\\times\$([0-9.]+), the methodological \$\\times\$([0-9.]+)"
)
_REPRESENTATIONAL_FLAT = re.compile(
    r"The representational dimension stays flat \(\$\\times\$([0-9.]+)\)"
)
_GROW_MOST = "the ones that grow most in proportion"
_TRIPLES_DOUBLES = "the first triples and the second more than doubles"
_FORMATIVE_DECLINES = "The formative dimension declines."

_STATUS_ENUM = re.compile(
    r"the proportion in journals ranges from (?P<vacuum>\d+)\\% in vacuum"
    r" selection down to (?P<ontological>\d+)\\% in the ontological dimension:"
    r" (?P<metaphysical>\d+)\\% in the metaphysical,"
    r" (?P<three_dimensions>\d+)\\% in the methodological, the"
    r" representational, and the formative, and"
    r" (?P<epistemological>\d+)\\% in the epistemological"
)
_LESS_THAN_THE_FIELD = (
    "What is written on each of the dimensions reaches the journals less"
    " often than work in the field as a whole"
)
_FIELD_SHARE = re.compile(
    r"(?P<journal>[\d,]+) of the (?P<total>[\d,]+) on string theory or"
    r" quantum gravity, (?P<percent>\d+)\\%"
)
_SUR_STATUS = re.compile(
    r"In \$S\\wedge U\\wedge R\$, of (?P<all>[\d,]+) records only"
    r" (?P<journal>[\d,]+) are journal articles"
)


# -----------------------------------------------------------------------
# local readers: the harness keeps table cells as raw TeX and offers no
# number parser, no paragraph reader and no round-1 query reader, and no
# helper here may print — these only parse or raise.
# -----------------------------------------------------------------------
def _integer(cell: str) -> int:
    """The printed integer of a cell: ``6,601`` -> 6601."""
    text = cell.strip()
    assert re.fullmatch(r"\d{1,3}(?:,\d{3})*", text), f"not a printed integer: {cell!r}"
    return int(text.replace(",", ""))


def _rate(cell: str) -> float:
    """The per-thousand figure of a cell (``73.8``, ``2.0``, ``111.8``)."""
    match = re.fullmatch(r"\d+(?:\.\d+)?", cell.strip())
    assert match is not None, f"not a printed rate: {cell!r}"
    return float(match.group())


def _change(cell: str) -> float:
    """The change ratio of a cell (``$\times$1.2``, ``$\times$1.05``)."""
    match = re.fullmatch(r"\$\\times\$(\d+(?:\.\d+)?)", cell.strip())
    assert match is not None, f"not a printed change cell: {cell!r}"
    return float(match.group(1))


def _paragraph(header: str) -> str:
    """The main.tex paragraph that opens with ``header``, up to its end."""
    text = read_manuscript()
    assert text.count(header) == 1, f"anchor paragraph not unique: {header!r}"
    start = text.index(header)
    end = text.index(r"\paragraph{", start + 1)
    return text[start:end]


def _series_paragraph() -> str:
    """The ``Series by period`` paragraph, up to the table it introduces."""
    text = read_manuscript()
    assert text.count(_SERIES_HEADER) == 1, "the Series by period paragraph"
    start = text.index(_SERIES_HEADER)
    end = text.index(r"\begin{table}", start)
    return text[start:end]


def _ronda1_total(etiqueta: str) -> int:
    """The single ``ronda1_resultados.json`` query total for ``etiqueta``."""
    hits = [
        entry["total"]
        for entry in _RONDA1["consultas"]
        if entry.get("etiqueta") == etiqueta
    ]
    assert len(hits) == 1, f"ronda1 {etiqueta!r}: {len(hits)} queries"
    return hits[0]


# -----------------------------------------------------------------------
# the computations this module asserts (reproducir_estimaciones.py §periodos
# and §estatus; no assertion and no print lives here, only arithmetic)
# -----------------------------------------------------------------------
def _per_thousand(dimension: str) -> list[float]:
    """The three per-thousand figures of a dimension, rounded as printed.

    ``series_periodos_metodo.json`` ``formato``: each dimension list is
    ``[total, 2000-2009, 2010-2019, 2020-2026]``, so period *i* is index
    ``i + 1`` and its base corpus is ``base[i]``.
    """
    counts = _SERIES[dimension]
    return [
        round(1000 * counts[index + 1] / _BASE_PERIODS[index], 1)
        for index in range(3)
    ]


def _change_ratio(dimension: str) -> float:
    """The change ratio of a dimension: last period / first period.

    The ratio of the two unrounded per-thousand figures (reproducir_
    estimaciones.py: ``cambio = (1000·SP[d][3]/base[2]) / (1000·SP[d][1]/base[0])``),
    rounded to two decimals for the representational row and one for the
    rest — the precision the table prints.
    """
    counts = _SERIES[dimension]
    first = 1000 * counts[1] / _BASE_PERIODS[0]
    last = 1000 * counts[3] / _BASE_PERIODS[2]
    return round(last / first, 2 if dimension == "representacional" else 1)


def _journal_share(key: str) -> int:
    """The percentage of ``totales_revista_todos[key]`` that is journals."""
    journal, all_records = _TOTALES[key]
    return round(100 * journal / all_records)


# -----------------------------------------------------------------------
# the assertions
# -----------------------------------------------------------------------


def test_the_table_prints_the_header_the_base_row_and_seven_dimensions() -> None:
    """Shape of ``tab:periodos``: header + base row + the seven dimensions.

    Anchors: every first cell of ``\\label{tab:periodos}``, read through
    ``table_rows``. A dropped, added or renamed row moves this list.
    """
    rows = table_rows(TABLE)
    assert [cells[0] for cells in rows] == [
        "Level and dimension",
        "Base corpus (journal articles)",
        "Vacuum selection",
        "Ontological",
        "Methodological",
        "Epistemological",
        "Metaphysical",
        "Formative",
        "Representational",
    ], [cells[0] for cells in rows]
    for cells in rows:
        assert len(cells) == 5, cells


def test_the_header_names_the_three_periods_of_the_series_file() -> None:
    """Header: ``2000--2009``, ``2010--2019``, ``2020--2026``, ``Change``.

    Anchors: the header row of ``tab:periodos``. The three printed labels
    are the fixture's own ``periodos`` with the TeX en dash ``--`` of the
    first two, so the table cannot drift from the series it documents.
    """
    header = table_rows(TABLE)[0]
    assert header[0] == "Level and dimension"
    printed = [cell.replace("--", "-") for cell in header[1:4]]
    assert printed == list(_SERIES["periodos"]), printed
    assert header[4] == "Change"


def test_the_base_row_prints_the_period_totals_of_the_series_file() -> None:
    """``Base corpus (journal articles)``: 6,601 / 7,562 / 6,956.

    Anchors: the ``^Base corpus`` row of ``tab:periodos``, cells
    ``2000--2009``, ``2010--2019``, ``2020--2026`` — the exact integers
    of ``series_periodos_metodo.json`` ``base`` (the round compares them
    with ``comprobar``'s default ``tol=0``, i.e. equality). The three
    periods sum to 21,119, not to ``BASE_JOURNAL``: they start in 2000,
    and the fixture's own ``periodos_revista`` runs 1986--1995 … — so no
    sum over the printed row is asserted. The table prints no change for
    the base row.
    """
    cells = row_cells(TABLE, r"^Base corpus \(journal articles\)$")
    printed = tuple(_integer(cells[index]) for index in (1, 2, 3))
    assert printed == tuple(_BASE_PERIODS), (printed, _BASE_PERIODS)
    assert cells[4] == "", cells[4]


@pytest.mark.parametrize(
    "dimension, row_key", DIMS, ids=[dimension for dimension, _key in DIMS]
)
def test_the_dimension_row_prints_its_series_and_change(dimension: str, row_key: str) -> None:
    """The three per-thousand cells and the ``Change`` cell of a dimension.

    Anchors: the row anchored at ``row_key`` of ``tab:periodos``, cells
    ``2000--2009`` / ``2010--2019`` / ``2020--2026`` (per thousand) and
    ``Change``. Computed from ``series_periodos_metodo.json`` with the
    round's rule, compared at ``EQUALITY_EPS`` — reproducir_estimaciones.py
    ``comprobar(f'Periodos {d}: por mil y cambio', pm + [round(cambio,
    2 if d == 'representacional' else 1)], pub)`` with the default
    ``tol=0``.
    """
    cells = row_cells(TABLE, row_key)
    printed = [_rate(cells[index]) for index in (1, 2, 3)]
    printed.append(_change(cells[4]))
    computed = _per_thousand(dimension) + [_change_ratio(dimension)]

    for index, (shown, expected) in enumerate(zip(printed, computed), start=1):
        assert abs(shown - expected) <= EQUALITY_EPS, (
            f"{cells[0]}, cell {index}: main.tex prints {shown}, the series "
            f"{_SERIES[dimension][1:]} over {_BASE_PERIODS} give {expected}"
        )


def test_the_series_paragraph_prints_the_same_change_figures_as_the_table() -> None:
    """§4.1 prose: ``$\times$2.2`` ontological, ``$\times$1.7``
    methodological, ``($\times$1.05)`` representational.

    Anchors: the two figure clauses of the ``Series by period`` paragraph.
    Each printed figure must equal the change ratio computed from the
    series **and** the ``Change`` cell of the table, so the prose cannot
    drift from the table it describes.
    """
    paragraph = _series_paragraph()
    growth = _FOUNDRY_GROWTH.search(paragraph)
    assert growth is not None, "the foundational growth figures left main.tex"
    flat = _REPRESENTATIONAL_FLAT.search(paragraph)
    assert flat is not None, "the representational flat figure left main.tex"
    printed = {
        "ontologica": float(growth.group(1)),
        "metodologica": float(growth.group(2)),
        "representacional": float(flat.group(1)),
    }

    for dimension, shown in printed.items():
        expected = _change_ratio(dimension)
        cell = _change(row_cells(TABLE, ROW_KEYS[dimension])[4])
        assert abs(shown - expected) <= EQUALITY_EPS, (
            f"the paragraph prints ×{shown} for {dimension}, the series give "
            f"{expected}"
        )
        assert abs(shown - cell) <= EQUALITY_EPS, (
            f"the paragraph prints ×{shown} for {dimension}, the table cell "
            f"prints ×{cell}"
        )


def test_the_qualitative_change_claims_of_the_paragraph_hold() -> None:
    """§4.1 prose: grows / triples / doubles / declines / grows most.

    Anchors: the claim sentences of the ``Series by period`` paragraph
    (``the first triples and the second more than doubles``, ``The formative
    dimension declines``, ``the ones that grow most in proportion``) and
    the ``Change`` cell of each dimension named by them. Each claim is
    checked against the printed ratio and against the ratio computed from
    the series, at the precision the table prints.
    """
    paragraph = _series_paragraph()
    assert _TRIPLES_DOUBLES in paragraph, "the triples/doubles claim"
    assert _FORMATIVE_DECLINES in paragraph, "the formative decline claim"
    assert _GROW_MOST in paragraph, "the grows-most claim"

    claims: tuple[tuple[str, str, Callable[[float], bool]], ...] = (
        ("epistemologica", "the first triples", lambda value: value >= 3),
        ("metafisica", "the second more than doubles", lambda value: value >= 2),
        ("formativa", "the formative dimension declines", lambda value: value < 1),
        ("ontologica", "the foundational dimensions grow", lambda value: value > 1),
        ("metodologica", "the foundational dimensions grow", lambda value: value > 1),
    )
    for dimension, claim, holds in claims:
        printed = _change(row_cells(TABLE, ROW_KEYS[dimension])[4])
        computed = _change_ratio(dimension)
        assert holds(printed) and holds(computed), (
            f"{claim}: main.tex prints ×{printed}, the series give ×{computed}"
        )

    # "the epistemological and the metaphysical dimensions are the ones
    # that grow most in proportion": the two largest computed ratios.
    ranked = sorted(
        (dimension for dimension, _key in DIMS),
        key=_change_ratio,
        reverse=True,
    )
    assert ranked[:2] == ["epistemologica", "metafisica"], ranked


def test_the_status_sentence_prints_the_journal_share_of_every_dimension() -> None:
    """CQ2: 44 % vacuum selection, 30 % metaphysical, 28 % the three named,
    18 % and 17 % epistemological and ontological.

    Anchors: the enumeration sentence of the ``Publication status (CQ2)``
    paragraph — its five figures name the seven dimensions. Each is the
    round's ``round(100 × journal / all)`` over
    ``final_series_lugares_ciego.json`` ``totales_revista_todos``, at its
    default ``tol=0`` (reproducir_estimaciones.py ``comprobar(f'Estatus
    {d}: % en revista', round(100 * TOT[d][0] / TOT[d][1]), pub)``). The
    one figure the sentence prints for the methodological,
    representational and formative dimensions carries all three.
    """
    match = _STATUS_ENUM.search(_paragraph(_STATUS_HEADER))
    assert match is not None, "the CQ2 status enumeration left main.tex"
    printed = {name: int(value) for name, value in match.groupdict().items()}

    assert printed["vacuum"] == _journal_share("seleccion_vacio")
    assert printed["metaphysical"] == _journal_share("metafisica")
    assert printed["three_dimensions"] == _journal_share("metodologica")
    assert printed["three_dimensions"] == _journal_share("representacional")
    assert printed["three_dimensions"] == _journal_share("formativa")
    assert printed["epistemological"] == _journal_share("epistemologica")
    assert printed["ontological"] == _journal_share("ontologica")

    # "In every dimension most of the records are not journal articles":
    # no dimension reaches the half.
    shares = {dimension: _journal_share(dimension) for dimension, _key in DIMS}
    assert all(share < 50 for share in shares.values()), shares


def test_every_dimension_reaches_the_journals_less_than_the_field() -> None:
    """CQ2: what is written on each dimension reaches the journals less
    often than work in the field as a whole.

    Anchors: the comparison sentence of the ``Publication status (CQ2)``
    paragraph plus the figures already printed by this module's other
    sentences — the seven dimension shares of the enumeration and the
    ``48 %`` of the field share — against the shares recomputed from
    ``totales_revista_todos``.
    """
    paragraph = _paragraph(_STATUS_HEADER)
    assert _LESS_THAN_THE_FIELD in paragraph, "the field comparison claim"

    match = _FIELD_SHARE.search(paragraph)
    assert match is not None, "the CQ2 field-share sentence left main.tex"
    field_printed = int(match.group("percent"))

    enum = _STATUS_ENUM.search(paragraph)
    assert enum is not None, "the CQ2 status enumeration left main.tex"
    dimension_printed = [
        int(value) for name, value in enum.groupdict().items() if name != "three_dimensions"
    ]
    # the single figure of the three dimensions the sentence groups
    three = int(enum.group("three_dimensions"))
    dimension_printed += [three, three]

    field_computed = _journal_share("base")
    dimension_computed = [
        _journal_share(dimension) for dimension, _key in DIMS
    ]

    assert max(dimension_printed) < field_printed, (
        f"a dimension prints {max(dimension_printed)} % against the field's "
        f"{field_printed} %"
    )
    assert all(share < field_computed for share in dimension_computed), (
        dimension_computed,
        field_computed,
    )


def test_this_module_reads_only_declared_fixtures() -> None:
    """Every JSON this module loads is in ``instrument.harness.FIXTURES``.

    ``tests/test_contract.py`` proves each declared fixture resolves; this
    proves the dependency runs the other way too — nothing under
    the round's tree is read that the suite has not declared (and therefore
    nothing a renamed, dropped or truncated fixture could hide behind).
    """
    undeclared = [relative for relative in MY_FIXTURES if relative not in FIXTURES]
    assert undeclared == [], undeclared
