r"""The corpus sizes, the ten rows of ``tab:consultas`` and the query grammar.

PORT of ``reproducir_consultas.py`` (delivered corpus, RND-001) — the grammar half only
(TST-001 §1.1/§6). The script itself replays every URL against the live
OpenAlex API, so it is never executed here: what is testable offline is the
URL / filter / ``seed=7`` grammar of the queries it would replay, asserted
against the registries the round already ships, plus the corpus sizes and the
printed table the same round produced.

What each statement is backed by (the anchor convention of
``tests/README.md``: parse the figure out of ``main.tex``, recompute it from
the shipped JSON, assert they are equal):

* **Full corpus 55,094** — ``No work in the full corpus (55,094)`` (§4.1) =
  ``datos/ronda1_resultados.json`` → ``base todos`` (fecha 2026-10-30) =
  ``instrument.constants.BASE_ALL``.
* **Base corpus 26,546** — the ``tab:dimensiones`` caption
  ``... journal articles of the base corpus (26,546)`` **and** the abstract's
  ``in the title or abstract (26,546)`` = ``ronda1`` → ``base revista`` =
  ``BASE_JOURNAL``.
* **48 %** — ``26,546 of the 55,094 ... 48\%`` (CQ2): both printed counts
  equal the round-1 totals and the printed share equals
  ``round(100 * 26546 / 55094)``.
* **The ten rows of ``tab:consultas``** — each row's two cells parsed out of
  the ``longtable`` and compared with the fixture behind it: Line-1 ``$S$``
  from ``ronda1_resultados.json``; ``$S∧R`` / ``$S∧U`` / ``$S∧U∧R`` from
  ``datos/pc1_final.json``; ``$S∧T`` (and its printed date) from
  ``datos/linea1_ciego/toy/registro_toy_2026-11-03.json``; ``"AdS/CFT"`` and
  ``Hilbert-Polya`` from ``datos/linea2/registro/definicion_consultas_l2.json``
  cross-checked against the ``disc:`` entries of
  ``consultas_openalex_l2_2026-10-30.json``; the Line-2 ``$S$`` and the
  black-hole stratum from that registry cross-checked against
  ``_res_S_raw.json`` / ``_res_BH_raw.json`` (whose format note defines the
  stratum as col0−col2 / col1−col3); ``Separations`` from
  ``datos/linea2/l2_separaciones_precisas.json`` (formato
  ``[revista, todos]``).
* **The query grammar of §3.6** — every shipped query URL targets
  ``https://api.openalex.org/works?`` with a ``filter`` carrying the printed
  ``title_and_abstract.search`` token; ``primary_location.source.type:journal``
  appears in the filter **iff** the query is the journal side; the only
  ``group_by`` values are the two the manuscript names (``publication_year``
  for the series, ``primary_location.source.id`` for the grouping by journal);
  every sample URL carries ``sample`` and ``seed=7`` (the printed seed, the
  §3.5 seed and ``instrument.constants.SEED`` all agree) and no non-sample URL
  carries ``sample``.

**Finding F4 (port plan §5) is why the corpus sizes do not come from the
registry:** ``tests/fixtures/consultas_openalex.json`` is a dated snapshot that
still carries the old base totals (55,067 / 26,543 instead of 55,094 /
26,546, and 6,500 / 1,281 instead of 6,508 / 1,284 for ``$S∧U``). That
registry is therefore read **for the grammar only**; every corpus-size
assertion reads ``datos/ronda1_resultados.json`` and ``datos/pc1_final.json``,
the files the appendix dates to October 30, 2026.

No round script runs and no OpenAlex request is made: every fixture is the
round's committed data, read in place through ``instrument.harness``.
"""
from __future__ import annotations

import re
from datetime import datetime
from urllib.parse import parse_qs, urlparse

from instrument.cells import number, row_in
from instrument.constants import BASE_ALL, BASE_JOURNAL, SEED
from instrument.harness import FIXTURES, load_fixture, read_manuscript, table_rows

# The shipped JSON this module reads in place — all declared in
# instrument.harness.FIXTURES, so tests/test_contract.py proves they resolve
# (and test_this_module_reads_only_declared_fixtures proves this module does
# not reach for anything else).
MY_FIXTURES: tuple[str, ...] = (
    "consultas_openalex.json",
    "consultas_openalex_2026-10-29.json",
    "datos/ronda1_resultados.json",
    "datos/pc1_final.json",
    "datos/linea1_ciego/toy/registro_toy_2026-11-03.json",
    "datos/linea2/registro/consultas_openalex_l2_2026-10-30.json",
    "datos/linea2/registro/definicion_consultas_l2.json",
    "datos/linea2/registro/_res_S_raw.json",
    "datos/linea2/registro/_res_BH_raw.json",
    "datos/linea2/l2_separaciones_precisas.json",
)

RONDA1 = load_fixture("datos/ronda1_resultados.json")
PC1 = load_fixture("datos/pc1_final.json")
TOY = load_fixture("datos/linea1_ciego/toy/registro_toy_2026-11-03.json")
DEFINICION = load_fixture("datos/linea2/registro/definicion_consultas_l2.json")
REGISTRY_L2 = load_fixture("datos/linea2/registro/consultas_openalex_l2_2026-10-30.json")
RES_S = load_fixture("datos/linea2/registro/_res_S_raw.json")
RES_BH = load_fixture("datos/linea2/registro/_res_BH_raw.json")
SEPARACIONES = load_fixture("datos/linea2/l2_separaciones_precisas.json")

# The two Line-1 registries reproducir_consultas.py takes as input (its usage
# line names the 2026-10-29 file; both ship). Grammar only — see finding F4.
LINE1_REGISTRIES: tuple[tuple[str, dict], ...] = (
    ("consultas_openalex.json", load_fixture("consultas_openalex.json")),
    (
        "consultas_openalex_2026-10-29.json",
        load_fixture("consultas_openalex_2026-10-29.json"),
    ),
)

TABLE = "tab:consultas"
ENDPOINT = "https://api.openalex.org/works?"


# --------------------------------------------------------------------------
# Local helpers. The harness keeps table cells as raw TeX and offers no
# group-aware reader and no URL reader; assertions live in the tests, so
# these only parse or raise. The grouped-integer cell (``number``) and the
# unique-row match (``row_in``) are shared with test_consultas_l2 through
# instrument.cells.
# --------------------------------------------------------------------------
def _printed(pattern: str) -> str:
    """The first group ``pattern`` captures out of ``main.tex``."""
    match = re.search(pattern, read_manuscript())
    if match is None:
        raise ValueError(f"anchor not found in main.tex: {pattern}")
    return match.group(1)


def _texttt(pattern: str) -> str:
    """The literal a ``\\texttt{...}`` anchor prints, TeX ``\\_`` undone."""
    return _printed(pattern).replace(r"\_", "_")


def _groups() -> tuple[list[list[str]], list[list[str]]]:
    """The two groups of ``tab:consultas``.

    ``$S$`` is printed once per line of the corpus, so the split is
    structural: Line 1 runs to the Hilbert-Pólya query, Line 2 from there to
    the end of the table. Local to this module: the harness has no
    group-aware reader.
    """
    rows = table_rows(TABLE)
    cuts = [index for index, cells in enumerate(rows) if "Hilbert-Polya" in cells[0]]
    if len(cuts) != 1:
        raise ValueError(f"Hilbert-Polya row: {len(cuts)} matches in {TABLE}")
    return rows[: cuts[0] + 1], rows[cuts[0] + 1 :]


def _pair(cells: list[str]) -> tuple[int, int]:
    """The (All, Journal) pair a ``tab:consultas`` row prints."""
    return number(cells[1]), number(cells[2])


def _ronda1_total(etiqueta: str) -> int:
    """The single ``ronda1_resultados.json`` query total for ``etiqueta``."""
    hits = [entry["total"] for entry in RONDA1["consultas"] if entry.get("etiqueta") == etiqueta]
    if len(hits) != 1:
        raise ValueError(f"ronda1 {etiqueta!r}: {len(hits)} queries")
    return hits[0]


def _queries() -> list[tuple[str, dict]]:
    """Every shipped query URL this module checks: ``(source file, entry)``."""
    queries: list[tuple[str, dict]] = []
    for name, registry in LINE1_REGISTRIES:
        queries.extend((name, entry) for entry in registry["consultas"])
    queries.extend(
        ("datos/ronda1_resultados.json", entry) for entry in RONDA1["consultas"]
    )
    queries.extend(
        ("datos/linea2/registro/consultas_openalex_l2_2026-10-30.json", entry)
        for entry in REGISTRY_L2["consultas"]
    )
    return queries


def _params(entry: dict) -> dict[str, list[str]]:
    """The query parameters of a registry entry's URL."""
    return parse_qs(urlparse(entry["url"]).query)


def _is_sample(entry: dict) -> bool:
    """Whether an entry is one of the round's random samples.

    The Line-1 registries and the Line-2 registry tag it with ``tipo``;
    ``ronda1_resultados.json`` tags it in the ``etiqueta`` instead.
    """
    if "tipo" in entry:
        return entry["tipo"] == "muestra"
    return "muestra" in entry.get("etiqueta", "")


# --------------------------------------------------------------------------
# The corpus sizes (§4.1 and the CQ2 sentence).
# --------------------------------------------------------------------------
def test_full_corpus_is_the_ronda1_base_total():
    """§4.1 ``No work in the full corpus (55,094)`` is the round-1 base.

    Anchors: ``No work in the full corpus \\(55,094\\)``. The value is the
    ``base todos`` query of ``datos/ronda1_resultados.json`` (fecha
    2026-10-30) and the shared ``BASE_ALL``. The Line-1 registry's own base
    total is the older snapshot of finding F4 and is deliberately not read
    here.
    """
    printed = number(_printed(r"No work in the full corpus \(([0-9,]+)\)"))

    assert printed == _ronda1_total("base todos")
    assert printed == BASE_ALL


def test_base_corpus_is_the_ronda1_journal_total():
    """The base corpus 26,546 of §4.1 is the round-1 journal total.

    Anchors: the ``tab:dimensiones`` caption ``per thousand journal articles
    of the base corpus \\(26,546\\)`` **and** the abstract ``in the title or
    abstract \\(26,546\\)`` — both printed occurrences of the figure. The
    value is the ``base revista`` query of ``datos/ronda1_resultados.json``
    and the shared ``BASE_JOURNAL``.
    """
    caption = number(
        _printed(r"per thousand journal articles of the base corpus \(([0-9,]+)\)")
    )
    abstract = number(_printed(r"in the title or abstract \(([0-9,]+)\)"))

    assert caption == _ronda1_total("base revista")
    assert abstract == _ronda1_total("base revista")
    assert caption == abstract == BASE_JOURNAL


def test_the_journal_share_of_the_field_is_48_percent():
    """CQ2: 26,546 of the 55,094 are journal articles — 48 %.

    Anchors: ``([0-9,]+) of the ([0-9,]+) on string theory or quantum
    gravity, ([0-9]+)\\%``. Both printed counts are the round-1 totals and
    the printed share is what they compute to.
    """
    match = re.search(
        r"([0-9,]+) of the ([0-9,]+) on string theory or quantum gravity, ([0-9]+)\\%",
        read_manuscript(),
    )
    assert match is not None, "the CQ2 share sentence of main.tex"
    journal, total, percent = (
        number(match.group(1)),
        number(match.group(2)),
        int(match.group(3)),
    )

    assert journal == _ronda1_total("base revista") == BASE_JOURNAL
    assert total == _ronda1_total("base todos") == BASE_ALL
    assert percent == round(100 * journal / total)


# --------------------------------------------------------------------------
# Table tab:consultas — the ten rows this module backs (A.2).
# --------------------------------------------------------------------------
def test_line1_base_s_row_is_the_ronda1_pair():
    """``tab:consultas`` Line 1 ``$S$``: 55,094 / 26,546.

    Anchors: the first ``$S$`` row of the table, cells ``55,094`` (All) and
    ``26,546`` (Journal) — the two round-1 base totals and the shared
    ``BASE_ALL`` / ``BASE_JOURNAL``.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"^\$S\$$"))

    assert printed == (_ronda1_total("base todos"), _ronda1_total("base revista"))
    assert printed == (BASE_ALL, BASE_JOURNAL)


def test_s_and_r_row_is_the_pc1_count():
    """``tab:consultas`` ``$S∧R$``: 1,310 all records, 368 journals.

    Anchors: the ``$S\\wedge R$, with $R$ the representational dimension``
    row, cells ``1,310`` / ``368``. Both are ``conteos.S_R`` of
    ``datos/pc1_final.json`` (fecha 2026-10-30): ``todos`` / ``revista``.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"^\$S\\wedge R\$"))
    counts = PC1["conteos"]["S_R"]

    assert printed == (counts["todos"], counts["revista"])


def test_s_and_u_row_is_the_pc1_count():
    """``tab:consultas`` ``$S∧U$``: 6,508 all records, 1,284 journals.

    Anchors: the ``$S\\wedge U$, with $U$ = ...`` row, cells ``6,508`` /
    ``1,284``. Both are ``conteos.S_U`` of ``datos/pc1_final.json`` — the
    file finding F4 points at, not the registry's older 6,500 / 1,281.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"^\$S\\wedge U\$"))
    counts = PC1["conteos"]["S_U"]

    assert printed == (counts["todos"], counts["revista"])


def test_s_and_u_and_r_row_is_the_pc1_count():
    """``tab:consultas`` ``$S∧U∧R$``: 385 all records, 38 journals.

    Anchors: the ``$S\\wedge U\\wedge R$`` row, cells ``385`` / ``38``.
    Both are ``conteos.S_U_R`` of ``datos/pc1_final.json``.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"^\$S\\wedge U\\wedge R\$"))
    counts = PC1["conteos"]["S_U_R"]

    assert printed == (counts["todos"], counts["revista"])


def test_s_and_t_row_is_the_toy_registry_count_and_date():
    """``tab:consultas`` ``$S∧T$``: 582 / 247, dated November 3, 2026.

    Anchors: the ``$S\\wedge T$, with $T$ = "toy model" (November 3, 2026)``
    row, cells ``582`` / ``247`` and the printed date in its first cell. The
    counts are ``conteos.S_T_todos`` / ``S_T_journal`` of
    ``registro_toy_2026-11-03.json`` and the date is that file's ``fecha``.
    """
    line1, _ = _groups()
    cells = row_in(line1, r"^\$S\\wedge T\$")

    printed = _pair(cells)
    counts = TOY["conteos"]
    assert printed == (counts["S_T_todos"]["total"], counts["S_T_journal"]["total"])

    date_match = re.search(r"\((\w+ \d+, \d{4})\)", cells[0])
    assert date_match is not None, cells[0]
    printed_date = datetime.strptime(date_match.group(1), "%B %d, %Y").date()
    assert printed_date == datetime.strptime(TOY["fecha"], "%Y-%m-%d").date()


def test_ads_cft_row_is_the_discussion_query_total():
    """``tab:consultas`` ``"AdS/CFT"``: 7,937 all records, 4,158 journals.

    Anchors: the ``\\texttt{"AdS/CFT"}, in all of OpenAlex`` row, cells
    ``7,937`` / ``4,158``. Both are ``consultas_discusion.adscft`` of
    ``definicion_consultas_l2.json`` and, independently, the ``disc:adscft``
    entries of ``consultas_openalex_l2_2026-10-30.json``.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"AdS/CFT"))

    discusion = DEFINICION["consultas_discusion"]["adscft"]
    registry = [
        entry["total"]
        for entry in REGISTRY_L2["consultas"]
        if entry["id"] == "disc:adscft"
    ]

    assert printed == (discusion["total_todos"], discusion["total_revista"])
    assert sorted(registry) == sorted(printed)


def test_hilbert_polya_row_is_the_discussion_query_total():
    """``tab:consultas`` ``Hilbert-Polya``: 866 all records, 38 journals.

    Anchors: the ``("Hilbert-Polya" OR "Hilbert-Pólya"), in all of OpenAlex``
    row, cells ``866`` / ``38``. Both are
    ``consultas_discusion.hilbert_polya`` of ``definicion_consultas_l2.json``
    and the ``disc:hilbert_polya`` entries of the Line-2 registry.
    """
    line1, _ = _groups()
    printed = _pair(row_in(line1, r"Hilbert-Polya"))

    discusion = DEFINICION["consultas_discusion"]["hilbert_polya"]
    registry = [
        entry["total"]
        for entry in REGISTRY_L2["consultas"]
        if entry["id"] == "disc:hilbert_polya"
    ]

    assert printed == (discusion["total_todos"], discusion["total_revista"])
    assert sorted(registry) == sorted(printed)


def test_separations_row_is_the_precise_separations_count():
    """``tab:consultas`` ``Separations``: 3 all records, 0 journals.

    Anchors: the ``Separations: $S$ without holography ... AND "Lawvere fixed
    point"`` row, cells ``3`` (All) and ``0`` (Journal). Both come from
    ``conteos["Lawvere fixed point"]`` of ``l2_separaciones_precisas.json``,
    whose ``formato`` is ``[revista, todos]``.
    """
    _, line2 = _groups()
    printed = _pair(row_in(line2, r"^Separations: \$S\$ without"))

    lawvere = SEPARACIONES["conteos"]["Lawvere fixed point"]

    assert printed == (lawvere[1], lawvere[0])


# --------------------------------------------------------------------------
# The query grammar of §3.6, asserted against the shipped registries.
# --------------------------------------------------------------------------
def test_every_query_url_targets_the_openalex_endpoint_with_the_printed_filter():
    """§3.6/A.2: every query hits the OpenAlex works endpoint with the filter.

    Anchors: ``the filter \\texttt{title\\_and\\_abstract.search}`` (§3.6)
    and ``Queries to the OpenAlex API of October 30, 2026, with re-runs
    on October 31 and November 3, 2026, using the filter
    \\texttt{title\\_and\\_abstract.search}`` (A.2) — both print the same
    token. Every URL of the two Line-1 registries, of
    ``ronda1_resultados.json`` and of the Line-2 registry starts with the
    endpoint, carries a ``filter`` parameter containing that token, and each
    registry that declares its ``campo`` declares exactly that token.
    """
    token = _texttt(r"the filter \\texttt\{(title\\_and\\_abstract\.search)\}")
    appendix_token = _texttt(
        r"Queries to the OpenAlex API of \w+ \d+, \d{4}, with re-runs on "
        r"\w+ \d+ and \w+ \d+, \d{4}, using the filter "
        r"\\texttt\{(title\\_and\\_abstract\.search)\}"
    )
    assert token == appendix_token == "title_and_abstract.search"

    for name, registry in LINE1_REGISTRIES + (
        ("datos/linea2/registro/consultas_openalex_l2_2026-10-30.json", REGISTRY_L2),
    ):
        assert registry["campo"] == token, name

    for name, entry in _queries():
        assert entry["url"].startswith(ENDPOINT), (name, entry["url"])
        assert _params(entry).get("filter"), (name, entry["url"])
        assert token in _params(entry)["filter"][0], (name, entry["url"])


def test_the_journal_filter_is_the_token_the_manuscript_prints():
    """§3.6/A.2: the journal filter marks exactly the journal-side queries.

    Anchors: ``the journal filter is \\texttt{primary_location...journal}``
    (§3.6) and ``` ``Journal,'' only \\texttt{primary_location...journal}```
    (A.2) — both print the same token, which also names the ``Journal``
    column of ``tab:consultas``. In every registry that carries the
    ``solo_revista`` flag the token is in the filter iff the flag is set; the
    round-1 file carries no flag, so its side is asserted the way the corpus
    row needs it: every query whose ``etiqueta`` says ``todos`` is the All
    side (no token) and every other one is the journal side.
    """
    token = _texttt(
        r"the journal filter is \\texttt\{(primary\\_location\.source\.type:journal)\}"
    )
    appendix_token = _texttt(
        r"``Journal,'' only \\texttt\{(primary\\_location\.source\.type:journal)\}"
    )
    assert token == appendix_token == "primary_location.source.type:journal"

    header = table_rows(TABLE)[0]
    assert header == ["Query", "All", "Journal"], header

    for name, registry in LINE1_REGISTRIES + (
        ("datos/linea2/registro/consultas_openalex_l2_2026-10-30.json", REGISTRY_L2),
    ):
        for entry in registry["consultas"]:
            filter_param = _params(entry).get("filter", [""])[0]
            assert (token in filter_param) is bool(entry["solo_revista"]), (
                name,
                entry["url"],
            )

    violations = [
        entry.get("etiqueta")
        for entry in RONDA1["consultas"]
        if ("todos" in entry.get("etiqueta", ""))
        is (token in _params(entry).get("filter", [""])[0])
    ]
    assert violations == [], violations


def test_the_series_and_the_journal_grouping_use_the_printed_group_by():
    """§3.6: the series group by ``publication_year``, the journals by source.

    Anchors: ``the series use the filter \\texttt{publication_year}`` and
    ``\\texttt{group\\_by=primary_location.source.id}``. Across every
    shipped query the only ``group_by`` values are exactly those two printed
    tokens, both occur, and every query that groups is one of the registry's
    grouping (``agrupacion``) queries.
    """
    year = _texttt(r"the series use the filter \\texttt\{(publication\\_year)\}")
    grouping = _texttt(
        r"\\texttt\{(group\\_by=primary\\_location\.source\.id)\}"
    )
    assert year == "publication_year"
    assert grouping.startswith("group_by=")
    source_id = grouping.split("=", 1)[1]

    seen: set[str] = set()
    for name, entry in _queries():
        group_by = _params(entry).get("group_by")
        if not group_by:
            continue
        assert group_by[0] in {year, source_id}, (name, group_by[0])
        if "tipo" in entry:
            assert entry["tipo"] == "agrupacion", (name, entry["tipo"])
        seen.add(group_by[0])

    assert seen == {year, source_id}, seen


def test_every_sample_is_drawn_with_sample_and_seed_seven():
    """§3.6/§3.5: every sample URL carries ``sample`` and ``seed=7``.

    Anchors: ``\\texttt{sample} with \\texttt{seed=7}`` (§3.6) and ``the
    random sampling function of OpenAlex and seed 7`` (§3.5) — both printed
    seeds, and ``instrument.constants.SEED``, must agree. Every sample of
    the two Line-1 registries, of ``ronda1_resultados.json`` and of the
    Line-2 registry draws with that seed, carries its ``sample`` size, and
    no non-sample query carries ``sample`` at all.
    """
    seed = _printed(r"\\texttt\{sample\} with \\texttt\{seed=(\d+)\}")
    seed_line1 = _printed(
        r"random sampling function of OpenAlex and seed (\d+)"
    )
    assert seed == seed_line1 == str(SEED), (seed, seed_line1, SEED)

    for name, entry in _queries():
        params = _params(entry)
        if _is_sample(entry):
            assert params.get("sample"), (name, entry["url"])
            assert params.get("seed") == [seed], (name, params.get("seed"))
            if entry.get("semilla") is not None:
                assert entry["semilla"] == seed, (name, entry["semilla"])
        else:
            assert "sample" not in params, (name, entry["url"])


# --------------------------------------------------------------------------
# Suite hygiene: this module only reads fixtures the harness declares.
# --------------------------------------------------------------------------
def test_this_module_reads_only_declared_fixtures():
    """Every JSON this module loads is in ``instrument.harness.FIXTURES``.

    ``tests/test_contract.py`` proves each declared fixture resolves; this
    proves the dependency runs the other way too — nothing under the old round
    is read that the suite has not declared (and therefore nothing a
    renamed, dropped or truncated fixture could hide behind).
    """
    undeclared = [relative for relative in MY_FIXTURES if relative not in FIXTURES]
    assert undeclared == [], undeclared
