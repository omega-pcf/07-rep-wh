r"""The Line-2 query registry of appendix A.2 and the arithmetic it prints.

PORT of ``generar_registro_l2.py`` (delivered corpus, RND-001) (TST-001
§1.1/§6). The registry the script builds,
``consultas_openalex_l2_2026-10-30.json`` (346 queries), carries the totals
behind the Line-2 rows of table ``tab:consultas`` and behind the
``Separations`` group of ``tab:matriz2``; every assertion here parses a
printed figure out of ``main.tex`` (the anchor convention) and compares it
with the value recomputed from the shipped JSON:

* the Line-2 base corpus ``$S$`` — 107,621 all / 58,996 in journals — from
  the registry's ``base``/``S`` entries, cross-checked against
  ``_res_S_raw.json``;
* the black-hole stratum row, printed as a difference: All =
  164,634 − 11,860 = 152,774 and Journal = 96,161 − 5,792 = 90,369. The
  operands come from the registry's ``base``/``BH`` and ``base``/``BH_y_S``
  entries and from ``_res_BH_raw.json``, whose own format note defines the
  stratum as col0−col2 / col1−col3;
* the ``Separations`` row of ``tab:consultas`` — 3 in all records, 0 in
  journals — from the precise-separations file ``l2_separaciones_precisas.json``
  (``conteos["Lawvere fixed point"]``, formato ``[revista, todos]``);
* the two discussion queries the registry computes, ``disc:adscft``
  (7,937 / 4,158) and ``disc:hilbert_polya`` (866 / 38), cross-checked
  against ``definicion_consultas_l2.json``;
* the ``Separations`` group header of ``tab:matriz2`` — ``$S$`` 372;
  black holes 537 — the journal union of the same stratum.

No round script runs and no OpenAlex request is made: the fixtures are the
round's committed data, read in place through ``instrument.harness``. The
Line-1 registry ``consultas_openalex.json`` is deliberately **not** read —
its totals differ from the printed table by design (finding F4 of the
port plan), and the Line-1 rows of ``tab:consultas`` belong to
``test_corpus_consultas``.
"""
from __future__ import annotations

import re

from instrument.cells import number, row_in
from instrument.harness import load_fixture, read_manuscript, row, table_rows

# The shipped JSON this module reads in place (all declared in
# instrument.harness.FIXTURES, so tests/test_contract.py proves they resolve).
REGISTRY = load_fixture(
    "datos/linea2/registro/consultas_openalex_l2_2026-10-30.json"
)
DEFINICION = load_fixture("datos/linea2/registro/definicion_consultas_l2.json")
RES_S = load_fixture("datos/linea2/registro/_res_S_raw.json")
RES_BH = load_fixture("datos/linea2/registro/_res_BH_raw.json")
SEPARACIONES = load_fixture("datos/linea2/l2_separaciones_precisas.json")

# The row label this module anchors on.
TABLE = "tab:consultas"


def _line2_rows() -> list[list[str]]:
    """The rows of the Line-2 group of ``tab:consultas``.

    ``row()`` returns the first match and ``$S$`` is printed once per line
    of the corpus, so the group is delimited structurally: it opens after
    the last Line-1 row (the Hilbert-Polya query) and runs to the end of
    the table. Local to this module: the harness has no group-aware reader.
    """
    rows = table_rows(TABLE)
    last_line1 = max(
        index for index, cells in enumerate(rows) if "Hilbert-Polya" in cells[0]
    )
    return rows[last_line1 + 1 :]


def _line2_row(pattern: str) -> list[str]:
    """The single row of the Line-2 group whose first cell matches ``pattern``.

    The group is this module's to delimit; the unique-row match itself is
    ``instrument.cells.row_in`` (shared with test_corpus_consultas).
    """
    return row_in(_line2_rows(), pattern, scope="Line-2 rows")


def _total(query_id: str, stratum: str, journal: bool) -> int:
    """The one registry total for ``query_id``/``stratum``/side.

    ``journal=True`` is the ``solo_revista`` side (the ``Journal`` column),
    ``False`` the ``All`` column.
    """
    hits = [
        entry["total"]
        for entry in REGISTRY["consultas"]
        if entry["id"] == query_id
        and entry["estrato"] == stratum
        and entry["solo_revista"] is journal
    ]
    if len(hits) != 1:
        raise ValueError(
            f"{query_id}/{stratum}/journal={journal}: {len(hits)} registry entries"
        )
    return hits[0]


def test_line2_base_s_row_equals_the_registry_total():
    """``tab:consultas`` Line 2 ``$S$`` is the registry's ``base``/``S`` total.

    Anchors: the ``$S$`` row of the Line-2 group, cells ``107,621`` (All)
    and ``58,996`` (Journal); the same totals are the ``base`` entry of
    ``_res_S_raw.json``.
    """
    printed = _line2_row(r"^\$S\$")
    printed_all, printed_journal = number(printed[1]), number(printed[2])

    assert printed_all == _total("base", "S", journal=False)
    assert printed_all == RES_S["base"][1]
    assert printed_journal == _total("base", "S", journal=True)
    assert printed_journal == RES_S["base"][0]


def test_black_hole_stratum_all_is_164634_minus_11860():
    """The All cell of the black-hole stratum row is 164,634 − 11,860.

    Anchors: the ``Black-hole stratum`` row of ``tab:consultas``, cell
    ``152,774``. The operands are the registry's ``base``/``BH`` and
    ``base``/``BH_y_S`` totals and the raw counts of ``_res_BH_raw.json``
    (format note: estrato BH = col1 − col3 for All).
    """
    printed = number(_line2_row(r"^Black-hole stratum")[1])

    bh_all = _total("base", "BH", journal=False)
    bh_and_s_all = _total("base", "BH_y_S", journal=False)
    raw = RES_BH["datos"]["base"]

    assert printed == bh_all - bh_and_s_all
    assert printed == raw[1] - raw[3]
    assert printed == RES_S["base"][3]


def test_black_hole_stratum_journal_is_96161_minus_5792():
    """The Journal cell of the black-hole stratum row is 96,161 − 5,792.

    Anchors: the ``Black-hole stratum`` row of ``tab:consultas``, cell
    ``90,369``. Same sources as the All cell, on the ``solo_revista`` side
    (``_res_BH_raw.json``: estrato BH = col0 − col2 for journals).
    """
    printed = number(_line2_row(r"^Black-hole stratum")[2])

    bh_journal = _total("base", "BH", journal=True)
    bh_and_s_journal = _total("base", "BH_y_S", journal=True)
    raw = RES_BH["datos"]["base"]

    assert printed == bh_journal - bh_and_s_journal
    assert printed == raw[0] - raw[2]
    assert printed == RES_S["base"][2]


def test_separations_row_is_the_precise_separations_count():
    """``tab:consultas`` Separations: 3 in all records, 0 in journals.

    Anchors: the ``Separations: $S$ without holography ... AND "Lawvere
    fixed point"`` row of the Line-2 group, cells ``3`` (All) and ``0``
    (Journal). Both come from the precise-separations file, whose
    ``formato`` is ``[revista, todos]``.
    """
    printed = _line2_row(r'^Separations: \$S\$ without .*Lawvere fixed point')
    printed_all, printed_journal = number(printed[1]), number(printed[2])

    lawvere = SEPARACIONES["conteos"]["Lawvere fixed point"]

    assert printed_all == lawvere[1]
    assert printed_journal == lawvere[0]


def test_adscft_row_equals_the_registry_discusion_total():
    """``tab:consultas`` "AdS/CFT" is the registry's ``disc:adscft`` total.

    Anchors: the ``\texttt{"AdS/CFT"}, in all of OpenAlex`` row, cells
    ``7,937`` (All) and ``4,158`` (Journal). The registry takes both from
    ``definicion_consultas_l2.json``, which this test checks as well.
    """
    printed = row(TABLE, "AdS/CFT")
    assert printed is not None
    printed_all, printed_journal = number(printed[1]), number(printed[2])

    discusion = DEFINICION["consultas_discusion"]["adscft"]

    assert printed_all == _total("disc:adscft", "todo_OpenAlex", journal=False)
    assert printed_all == discusion["total_todos"]
    assert printed_journal == _total("disc:adscft", "todo_OpenAlex", journal=True)
    assert printed_journal == discusion["total_revista"]


def test_hilbert_polya_row_equals_the_registry_discusion_total():
    """``tab:consultas`` "Hilbert-Polya" is the registry's ``disc:hilbert_polya``.

    Anchors: the ``("Hilbert-Polya" OR "Hilbert-Pólya")`` row, cells
    ``866`` (All) and ``38`` (Journal); same two sources as AdS/CFT.
    """
    printed = row(TABLE, "Hilbert-Polya")
    assert printed is not None
    printed_all, printed_journal = number(printed[1]), number(printed[2])

    discusion = DEFINICION["consultas_discusion"]["hilbert_polya"]

    assert printed_all == _total("disc:hilbert_polya", "todo_OpenAlex", journal=False)
    assert printed_all == discusion["total_todos"]
    assert printed_journal == _total(
        "disc:hilbert_polya", "todo_OpenAlex", journal=True
    )
    assert printed_journal == discusion["total_revista"]


def test_matriz2_separations_union_equals_the_registry():
    """``tab:matriz2`` Separations header: ``$S$`` 372; black holes 537.

    Anchors: the ``\\textbf{Separations} \\quad union in journals: $S$ 372;
    black holes 537`` group header of the Line-2 vocabulary matrix. Both
    figures are journal-side union counts of the ``rel:separaciones``
    query: the ``$S$`` side from the registry's ``S`` entry, the black-hole
    side as BH − BH∧S, exactly the stratum ``_res_BH_raw.json`` defines.
    """
    headers = [
        line
        for line in read_manuscript().splitlines()
        if r"\textbf{Separations}" in line
    ]
    assert len(headers) == 1, headers
    printed = re.search(
        r"union in journals: \$S\$ ([\d,]+); black holes ([\d,]+)", headers[0]
    )
    assert printed is not None, headers[0]
    printed_s, printed_bh = number(printed.group(1)), number(printed.group(2))

    res_s = RES_S["rel:separaciones"]
    raw = RES_BH["datos"]["rel:separaciones"]

    assert printed_s == _total("rel:separaciones", "S", journal=True)
    assert printed_s == res_s[0]
    assert printed_bh == (
        _total("rel:separaciones", "BH", journal=True)
        - _total("rel:separaciones", "BH_y_S", journal=True)
    )
    assert printed_bh == raw[0] - raw[2]
    assert printed_bh == res_s[2]
