r"""Backs the current caption of ``tab:dimensiones`` and the stopping rule of §3.4.

The caption of ``\label{tab:dimensiones}`` ends with the claim this
module checks: «All dimensions stopped expanding: six by the 5 % rule
within three rounds, the methodological one only at the fourth.» §3.4
of the manuscript — the *Construction of the vocabulary* subsection,
whose third criterion is *Expansion and stopping rule* — states the
rule those words refer to: «Expansion stopped when a round contributed
fewer than 5 % new relevant works to the dimension, or after four
rounds.» Both sentences are parsed out of ``main.tex`` and checked
against the round's shipped saturation data, never against a script's
output produced at run time.

The shipped data the caption's figures come from is
``datos/ronda3_resultados.json`` — the round-3 end state, whose
``ronda`` field is 3 and whose ``saturacion`` mapping speaks for each
of the seven dimensions. ``datos/saturacion_r2.json`` is the round-2
snapshot (finding F2 of
``docs/reports/20261202_TST-001_reconnaissance_and_port_plan.md``: four
flags false): it is **superseded** by that end state and is never
asserted as the end state here — the one test that reads it asserts
that it is stale, that three of its four false flags flipped by round 3,
and that its false set is not the end state's unsaturated set.

What is asserted:

* **The caption counts six, and the end state marks six.** The count
  word of the caption sentence (``six``) equals the number of
  dimensions ``datos/ronda3_resultados.json`` marks as having met the
  rule — the six whose ``saturacion`` string ends in ``satura`` without
  ``no satura``;
* **The methodological one is the only one left.** It is the only
  dimension the end state marks ``no satura``, the only one it sends to
  ``ronda 4 (última)``, the caption names it (``the methodological
  one``) and sends it to the fourth round — round 4, which is §3.4's
  four-round cap;
* **The round's percentages.** The three percentages the end state
  prints — ``0,2 %`` (vacuum selection), ``2,3 %`` (ontological) and
  ``8,3 %`` (methodological) — are the percentages its own counts give
  (``+1 / 433``, ``+3 / 132``, ``+15 / 180``), and they sit on the
  right side of §3.4's threshold: the two below 5 % are marked
  ``satura``, the one above it is marked ``no satura``;
* **The stopping rule itself**: §3.4 states the threshold as *5 %* and
  the cap as *four rounds*; the caption's *5 % rule* and *only at the
  fourth* are those same two figures;
* **All dimensions stopped**: every one of the seven carries coded
  rounds in ``datos/codificacion.json`` whose last one is within §3.4's
  cap, and the six the caption counts by the rule stopped within three
  rounds — the caption's *six* plus its *methodological one* are the
  seven;
* **The six are the complement**: among the seven expansion dimensions,
  the six are exactly those that are not the methodological one.

The shared computations of ``instrument.harness`` that fit are used
(``load_fixture``, ``read_manuscript``, ``row``); ``wilson``,
``krippendorff_alpha`` and ``stratified_estimate`` belong to the
estimate modules and apply to no figure here, so the small parsers this
module needs (caption sentence, §3.4 sentence and list, word-to-number,
coded rounds, the round-3 saturation strings) are local, and — like
every helper of the suite — they never assert and never print: the
assertions are the tests below.

========================================  ==============================
figure as printed                          anchor
========================================  ==============================
``All dimensions stopped expanding: six by
the 5 % rule within three rounds, the
methodological one only at the fourth.``  caption of
                                         ``\\label{tab:dimensiones}``:
                                         ``_claim()``
``Expansion stopped when a round
contributed fewer than 5 % new relevant
works … or after four rounds.``           §3.4 (vocabulary subsection):
                                         ``_rule()``
``vacuum selection, ontological, …
formative and institutional``             §3.4 dimension list:
                                         ``_dimension_list()``
``+1 / 433 = 0,2 %`` … ``+15 / 180 =
8,3 %`` / ``no satura: ronda 4 (última)`` round-3 ``saturacion``
                                         strings: ``_percent()``,
                                         ``_counts()``,
                                         ``_round_stated()``
========================================  ==============================
"""
from __future__ import annotations

import re
from pathlib import Path

from instrument.harness import (
    FIXTURES,
    load_fixture,
    read_manuscript,
    row,
)

TABLE = "tab:dimensiones"

# The three shipped JSON this module reads in place (all declared in
# instrument.harness.FIXTURES except the round-3 end state, which the
# declaration does not carry yet — test_this_module_reads_only_declared_
# fixtures pins that single exception; test_contract.py proves the
# declared ones resolve).
CODIFICACION = "datos/codificacion.json"
RONDA3 = "datos/ronda3_resultados.json"
SATURACION_R2 = "datos/saturacion_r2.json"  # superseded round-2 snapshot

MY_FIXTURES: tuple[str, ...] = (CODIFICACION, RONDA3, SATURACION_R2)

_CODIFICACION = load_fixture(CODIFICACION)
_RONDA3 = load_fixture(RONDA3)
_SATURACION_R2 = load_fixture(SATURACION_R2)

# The end state: the caption's figures are read off these strings.
_SAT: dict[str, str] = _RONDA3["saturacion"]

# The seven expansion dimensions of §3.4, keyed as the round's JSON keys
# them, with the name the manuscript gives each — the list of §3.4 (the
# dimension list of the vocabulary) and the rows of tab:dimensiones.
KEYS: tuple[str, ...] = (
    "seleccion_vacio",
    "metodologica",
    "ontologica",
    "metafisica",
    "epistemologica",
    "representacional",
    "formativa",
)
NAMES: dict[str, str] = {
    "seleccion_vacio": "vacuum selection",
    "metodologica": "methodological",
    "ontologica": "ontological",
    "metafisica": "metaphysical",
    "epistemologica": "epistemological",
    "representacional": "representational",
    "formativa": "formative",
}

# The one dimension still expanding at round 3, and the six that met the
# §3.4 rule — the six the caption counts, i.e. the seven minus the
# methodological one.
METHODOLOGICAL = "metodologica"
SIX: tuple[str, ...] = (
    "seleccion_vacio",
    "ontologica",
    "formativa",
    "metafisica",
    "epistemologica",
    "representacional",
)

# The percentages the round-3 end state prints for the three dimensions
# it evaluated in round 3 (Spanish decimal comma, as the fixture prints
# them); the other four strings carry no percentage — three read
# ``satura (r2)`` and formative reads ``sin candidatos retenidos``.
EXPECTED_PCT: dict[str, str] = {
    "seleccion_vacio": "0,2",
    "ontologica": "2,3",
    "metodologica": "8,3",
}

# Word-to-number for the spelled figures the manuscript prints in these
# two sentences (a numeral parses too, so "4 of them" is read as 4;
# the caption's *fourth* is read as 4).
_NUMBER: dict[str, int] = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "first": 1,
    "second": 2,
    "third": 3,
    "fourth": 4,
}

# -----------------------------------------------------------------------
# the anchors of main.tex (pure readers: None when the sentence moved,
# the caller asserts — the anchor convention of tests/README.md)
# -----------------------------------------------------------------------

# The caption that carries the label: its body ends at the closing brace
# (the caption of tab:dimensiones prints no brace of its own).
_CAPTION_OF = re.compile(
    r"\\caption\{(?P<text>[^}]*)\}\\label\{tab:dimensiones\}"
)

# The corrected claim, figures kept as groups: the count word, the
# threshold of the 5 % rule, the rounds the six stopped within, and the
# round the methodological one is sent to.
_CLAIM = re.compile(
    r"All dimensions stopped expanding: (?P<count>[a-z]+|\d+) by the "
    r"(?P<rule>\d+(?:\.\d+)?)\s*\\% rule within (?P<within>[a-z]+|\d+) "
    r"rounds, the (?P<method>[a-z]+) one only at the "
    r"(?P<fourth>[a-z]+|\d+)\."
)

# §3.4 = the subsection Construction of the vocabulary; its body runs to
# the next subsection (Coding of the samples).
_VOCABULARY = re.compile(
    r"\\subsection\{Construction of the vocabulary\}"
    r"\\label\{sec:vocabulario\}(?P<body>.*?)\\subsection\{",
    re.S,
)

# The stopping rule inside §3.4: the 5 % threshold and the four-round
# cap, the two figures the caption's last sentence refers to.
_RULE = re.compile(
    r"Expansion stopped when a round contributed fewer than "
    r"(?P<rule>\d+(?:\.\d+)?)\\% new relevant works to the dimension, "
    r"or after (?P<cap>[a-z]+|\d+) rounds\."
)

# The seven dimensions §3.4 distinguishes for Line 1.
_DIMENSION_LIST = re.compile(
    r"the dimensions that the proposal distinguishes: (?P<list>[^.]*?)\."
)

# A coded round of codificacion.json: ``r1-n20``, ``r1c-n50``,
# ``r2-incremento``, ``r3-incremento``. ``rC-campo-n50`` is the field
# vocabulary, not a numbered round, and carries no digit after the r.
_ROUND = re.compile(r"^r(\d+)")

# -----------------------------------------------------------------------
# the anchors of the round-3 saturation strings (fixture figures: the
# end state prints them, the tests parse them here)
# -----------------------------------------------------------------------

# ``+1 / 433 = 0,2 % satura``: the count the percentage is taken over.
_COUNTS = re.compile(r"\+(?P<num>\d+) / (?P<den>\d+)")

# ``= 0,2 %``: the percentage the round prints (Spanish decimal comma).
_PCT = re.compile(r"= (?P<pct>\d+,\d+) %")

# ``no satura: ronda 4 (última)``: the round the dimension goes to.
_ROUND_STATED = re.compile(r"ronda (?P<round>\d+) \(última\)")


def _caption() -> str | None:
    """The body of the caption that carries ``\\label{tab:dimensiones}``."""
    match = _CAPTION_OF.search(read_manuscript())
    return match.group("text") if match else None


def _claim() -> re.Match[str] | None:
    """The stopped-expanding sentence inside that caption, with its figures."""
    caption = _caption()
    return _CLAIM.search(caption) if caption is not None else None


def _rule() -> re.Match[str] | None:
    """The expansion-and-stopping-rule sentence of §3.4, with its figures."""
    subsection = _VOCABULARY.search(read_manuscript())
    if subsection is None:
        return None
    return _RULE.search(subsection.group("body"))


def _dimension_list() -> str | None:
    """The list of the seven dimensions §3.4 distinguishes for Line 1."""
    subsection = _VOCABULARY.search(read_manuscript())
    if subsection is None:
        return None
    match = _DIMENSION_LIST.search(subsection.group("body"))
    return match.group("list") if match else None


def _number(word: str) -> int | None:
    """The figure a spelled (or printed) number word states, None if unknown."""
    if word.isdigit():
        return int(word)
    return _NUMBER.get(word.lower())


def _rounds(dimension: str) -> list[int]:
    """The numbered rounds codified for the dimension, sorted, no repeats.

    The last of them is the round the dimension's records stop being
    coded at in the shipped coding — the stopping round this module
    asserts against §3.4's cap.
    """
    found: set[int] = set()
    for record in _CODIFICACION["registros"]:
        if record["dimension"] != dimension:
            continue
        match = _ROUND.match(record["ronda"])
        if match is not None:
            found.add(int(match.group(1)))
    return sorted(found)


def _marked_met(key: str) -> bool:
    """True when the end state's string marks the dimension as ``satura``.

    ``no satura`` also contains ``satura``, so the negative is excluded
    first: ``theory of everything +15 / 180 = 8,3 % no satura: ronda 4
    (última)`` is the one string that carries it.
    """
    text = _SAT[key]
    return "satura" in text and "no satura" not in text


def _met() -> set[str]:
    """The dimensions the round-3 end state marks as having met the rule."""
    return {key for key in KEYS if _marked_met(key)}


def _percent(key: str) -> str | None:
    """The percentage the end state prints for the dimension (``0,2``)."""
    match = _PCT.search(_SAT[key])
    return match.group("pct") if match else None


def _counts(key: str) -> tuple[int, int] | None:
    """The ``(added, base)`` counts the end state prints (``1 / 433``)."""
    match = _COUNTS.search(_SAT[key])
    if match is None:
        return None
    return int(match.group("num")), int(match.group("den"))


def _round_stated(key: str) -> int | None:
    """The round the end state sends the dimension to (``4``), None if none."""
    match = _ROUND_STATED.search(_SAT[key])
    return int(match.group("round")) if match else None


# -----------------------------------------------------------------------
# the assertions
# -----------------------------------------------------------------------


def test_the_caption_of_tab_dimensiones_states_the_stopping_claim() -> None:
    """The caption sentence of ``\\label{tab:dimensiones}``, with its figures.

    The anchor of the whole module: the caption ends in this sentence,
    so a rephrased caption loses the match and the figures this module
    backs (the count word, the 5 % threshold, the rounds within, the
    methodological one, the fourth round) have nowhere to live.
    """
    caption = _caption()
    assert caption is not None, "the caption of tab:dimensiones left main.tex"
    claim = _claim()
    assert claim is not None, (
        "the stopped-expanding sentence left the caption of tab:dimensiones: "
        f"{caption!r}"
    )
    # the sentence is the claim: six, the 5 % rule, three rounds, the
    # methodological one, the fourth round
    assert claim.group("count"), "the caption does not count its six"
    assert claim.group("rule"), "the caption does not state the rule threshold"
    assert claim.group("within"), "the caption does not state the rounds within"
    assert claim.group("method"), "the caption does not name the dimension left"
    assert claim.group("fourth"), "the caption does not state the fourth round"


def test_the_caption_counts_six_and_the_end_state_marks_the_same_six() -> None:
    """Caption: «six by the 5 % rule» == six dimensions marked ``satura``.

    The count word is parsed out of ``main.tex``; the number it states
    is asserted against ``datos/ronda3_resultados.json`` — the six
    dimensions whose ``saturacion`` string marks them as having met the
    rule — and against the six keys this module names.
    """
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    printed = _number(claim.group("count"))
    assert printed is not None, f"unreadable count in the caption: {claim.group('count')!r}"
    assert printed == 6, (
        f"the caption counts {claim.group('count')!r} = {printed}, not six"
    )
    met = _met()
    assert printed == len(met), (
        f"the caption counts {printed}, ronda3_resultados.json marks "
        f"{len(met)} as having met the rule ({sorted(met)})"
    )
    assert met == set(SIX), (
        f"the end state's six are {sorted(met)}, the caption's six are "
        f"{sorted(SIX)}"
    )


def test_the_methodological_one_is_the_only_dimension_left_at_round_three() -> None:
    """The methodological one: the only ``no satura``, sent to ``ronda 4``.

    The end state speaks at round 3 (its ``ronda`` field): exactly one
    dimension is marked not yet saturated, it is the one the caption
    names (``the methodological one``), the only one the end state sends
    to ``ronda 4 (última)`` — and the caption sends it to *the fourth*,
    the same round.
    """
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    assert int(_RONDA3["ronda"]) == 3, (
        f"ronda3_resultados.json states round {_RONDA3['ronda']!r}, not 3"
    )
    not_met = set(KEYS) - _met()
    assert not_met == {METHODOLOGICAL}, (
        f"the end state marks {sorted(not_met)} as not yet saturated at "
        f"round 3, only the methodological one is expected"
    )
    stated = {key for key in KEYS if _round_stated(key) is not None}
    assert stated == {METHODOLOGICAL}, (
        f"the end state sends {sorted(stated)} to a next round, only the "
        f"methodological one is expected"
    )
    assert _round_stated(METHODOLOGICAL) == 4, (
        f"the end state sends the methodological one to round "
        f"{_round_stated(METHODOLOGICAL)}, not to round 4"
    )
    assert "no satura: ronda 4 (última)" in _SAT[METHODOLOGICAL], (
        f"the methodological one's string is {_SAT[METHODOLOGICAL]!r}"
    )
    # the caption names the same dimension and sends it to the same round
    assert claim.group("method") == NAMES[METHODOLOGICAL], (
        f"the caption leaves {claim.group('method')!r} unsaturated, the "
        f"round-3 end state leaves {NAMES[METHODOLOGICAL]!r}"
    )
    fourth = _number(claim.group("fourth"))
    assert fourth == _round_stated(METHODOLOGICAL), (
        f"the caption sends the methodological one to round {fourth}, the "
        f"end state to round {_round_stated(METHODOLOGICAL)}"
    )


def test_the_round_percentages_the_end_state_prints_are_the_fixture_strings() -> None:
    """0,2 %, 2,3 % and 8,3 %: the percentages the round-3 strings print.

    Each of the three is parsed out of the end state's own
    ``saturacion`` string, checked against the counts printed beside it
    (``+1 / 433``, ``+3 / 132``, ``+15 / 180`` — recomputed to one
    decimal with the manuscript's comma), and placed on the right side
    of §3.4's threshold: below 5 % the string marks ``satura``, at or
    above it the string marks ``no satura``.
    """
    rule = _rule()
    assert rule is not None, "the stopping-rule sentence of §3.4 left main.tex"
    threshold = float(rule.group("rule"))
    carrying = {key for key in KEYS if _percent(key) is not None}
    assert carrying == set(EXPECTED_PCT), (
        f"the end state prints a percentage for {sorted(carrying)}, the "
        f"three round-3 evaluations are {sorted(EXPECTED_PCT)}"
    )
    for key, expected in EXPECTED_PCT.items():
        printed = _percent(key)
        assert printed is not None, f"{key}: the end state prints no percentage"
        assert printed == expected, (
            f"{key}: the end state prints {printed!r}, the round printed "
            f"{expected!r}"
        )
        assert f"{expected} %" in _SAT[key], (
            f"{key}: {_SAT[key]!r} does not print {expected!r} %"
        )
        counts = _counts(key)
        assert counts is not None, f"{key}: no counts beside the percentage"
        added, base = counts
        assert f"+{added} / {base}" in _SAT[key], (
            f"{key}: {_SAT[key]!r} does not print its own counts"
        )
        recomputed = f"{100.0 * added / base:.1f}".replace(".", ",")
        assert recomputed == printed, (
            f"{key}: {added} / {base} gives {recomputed} %, the end state "
            f"prints {printed} %"
        )
        value = float(printed.replace(",", "."))
        if value < threshold:
            assert _marked_met(key), (
                f"{key}: {printed} % is below the {threshold} % rule yet the "
                f"end state does not mark it satura ({_SAT[key]!r})"
            )
        else:
            assert not _marked_met(key), (
                f"{key}: {printed} % is at or above the {threshold} % rule "
                f"yet the end state marks it satura ({_SAT[key]!r})"
            )


def test_section_3_4_states_the_five_percent_rule_and_the_four_round_cap() -> None:
    """§3.4: threshold 5 %, cap four rounds — the caption's own two figures.

    Two independent anchors of ``main.tex`` must agree: the caption's
    *5 % rule* and *only at the fourth* against §3.4's *fewer than 5 %*
    and *after four rounds*.
    """
    rule = _rule()
    assert rule is not None, "the stopping-rule sentence of §3.4 left main.tex"
    threshold = float(rule.group("rule"))
    cap = _number(rule.group("cap"))
    assert threshold == 5.0, f"§3.4 states a {threshold} % rule, not 5 %"
    assert cap == 4, f"§3.4 states a {rule.group('cap')!r}-round cap, not four rounds"
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    assert float(claim.group("rule")) == threshold, (
        f"the caption's {claim.group('rule')} % rule is not §3.4's {threshold} %"
    )
    fourth = _number(claim.group("fourth"))
    assert fourth == cap, (
        f"the caption sends the methodological one to round {fourth}, §3.4 "
        f"stops expansion after {cap} rounds"
    )
    within = _number(claim.group("within"))
    assert within is not None, (
        f"unreadable rounds-within in the caption: {claim.group('within')!r}"
    )
    assert within <= cap, (
        f"the caption's six stop within {within} rounds, past §3.4's "
        f"{cap}-round cap"
    )


def test_the_six_are_the_complement_of_the_methodological_one_of_the_seven() -> None:
    """Among the seven expansion dimensions, the six are the rest.

    The seven are keyed by the round-3 end state, named by §3.4's
    dimension list and carried as rows of tab:dimensiones; the six the
    caption counts are exactly the seven minus the methodological one,
    and their count word says six.
    """
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    printed = _number(claim.group("count"))
    assert printed is not None, f"unreadable count in the caption: {claim.group('count')!r}"
    assert set(_SAT) == set(KEYS), (
        f"ronda3_resultados.json's saturacion keys {sorted(_SAT)}, the "
        f"seven are {sorted(KEYS)}"
    )
    listed = _dimension_list()
    assert listed is not None, "the dimension list of §3.4 left main.tex"
    listed = listed.lower()
    for key in KEYS:
        assert NAMES[key] in listed, (
            f"{key} ({NAMES[key]!r}) is not among the dimensions §3.4 "
            f"distinguishes: {listed!r}"
        )
        cells = row(TABLE, rf"(?i){re.escape(NAMES[key])}")
        assert cells is not None, f"{key} is not a row of tab:dimensiones"
    met = _met()
    assert met == set(KEYS) - {METHODOLOGICAL}, (
        f"the six are {sorted(met)}, the seven minus the methodological one "
        f"are {sorted(set(KEYS) - {METHODOLOGICAL})}"
    )
    assert printed == len(met) == len(KEYS) - 1, (
        f"the caption counts {printed}, the end state marks {len(met)} of "
        f"{len(KEYS)} dimensions"
    )


def test_every_dimension_stopped_expanding_within_the_cap_of_section_3_4() -> None:
    """All dimensions stopped: a coded stopping round, never past the cap.

    Each dimension's last numbered round in ``datos/codificacion.json``
    is the round its records stop being coded at; §3.4's cap bounds
    every one of them, and the six the caption counts by the rule stop
    within three rounds — the caption's *six* plus its *methodological
    one* are the seven the coding and the end state both carry.
    """
    rule = _rule()
    assert rule is not None, "the stopping-rule sentence of §3.4 left main.tex"
    cap = _number(rule.group("cap"))
    assert cap is not None, f"unreadable cap in §3.4: {rule.group('cap')!r}"
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    within = _number(claim.group("within"))
    assert within is not None, (
        f"unreadable rounds-within in the caption: {claim.group('within')!r}"
    )
    coded = {record["dimension"] for record in _CODIFICACION["registros"]}
    assert coded == set(KEYS), (
        f"codificacion.json codes {sorted(coded)}, the seven are {sorted(KEYS)}"
    )
    for key in KEYS:
        rounds = _rounds(key)
        assert rounds, f"{key}: no coded round — no stopping round in the shipped data"
        assert rounds[-1] <= cap, (
            f"{key} stops at round {rounds[-1]}, past §3.4's {cap}-round cap"
        )
    for key in SIX:
        rounds = _rounds(key)
        assert rounds[-1] <= within, (
            f"{key} is coded to round {rounds[-1]}, past the caption's "
            f"{within} rounds"
        )
    # six by the rule plus the methodological one are all dimensions
    assert len(_met()) + 1 == len(KEYS), (
        f"the caption's six plus its methodological one are "
        f"{len(_met()) + 1} dimensions, not the seven of §3.4"
    )


def test_the_round_2_saturation_snapshot_is_superseded_by_the_end_state() -> None:
    """``datos/saturacion_r2.json`` is the superseded round-2 snapshot.

    Finding F2 of the reconnaissance report reads four flags false off
    this file; the round-3 end state supersedes it: three of those four
    are marked ``satura`` by round 3, the three the snapshot already
    marked true are exactly the strings the end state labels
    ``satura (r2)``, and the snapshot's false set is *not* the end
    state's unsaturated set — so it is never the end state.
    """
    claim = _claim()
    assert claim is not None, "the caption sentence left main.tex"
    assert int(_RONDA3["ronda"]) == 3, (
        f"ronda3_resultados.json states round {_RONDA3['ronda']!r}, not 3"
    )
    assert set(_SATURACION_R2) == set(KEYS), (
        f"the round-2 snapshot keys {sorted(_SATURACION_R2)}, the seven are "
        f"{sorted(KEYS)}"
    )
    false_at_r2 = {key for key in KEYS if not _SATURACION_R2[key]["satura"]}
    true_at_r2 = set(KEYS) - false_at_r2
    assert len(false_at_r2) == 4, (
        f"the round-2 snapshot marks {len(false_at_r2)} flags false "
        f"({sorted(false_at_r2)}), finding F2 reads four"
    )
    # the snapshot's true three are exactly what the end state labels (r2)
    labelled_r2 = {key for key in KEYS if _SAT[key].endswith("(r2)")}
    assert true_at_r2 == labelled_r2, (
        f"the round-2 snapshot marks {sorted(true_at_r2)} true, the end "
        f"state labels {sorted(labelled_r2)} satura (r2)"
    )
    # three of its four false flags flipped by round 3: it is superseded
    flipped = false_at_r2 & _met()
    assert flipped == {"seleccion_vacio", "ontologica", "formativa"}, (
        f"the round-2 false flags that round 3 marks satura are "
        f"{sorted(flipped)}, not the expected three"
    )
    assert false_at_r2 - flipped == {METHODOLOGICAL}, (
        f"the round-2 false flags still false at round 3 are "
        f"{sorted(false_at_r2 - flipped)}, not only the methodological one"
    )
    # and its false set is not the end state's unsaturated set
    not_met = set(KEYS) - _met()
    assert false_at_r2 != not_met, (
        "the round-2 snapshot's false set is being read as the end state: "
        f"both are {sorted(not_met)}"
    )
    printed = _number(claim.group("count"))
    assert printed is not None, f"unreadable count in the caption: {claim.group('count')!r}"
    assert printed == len(_met()) != len(false_at_r2), (
        f"the caption counts {printed} (the end state's {len(_met())}), not "
        f"the round-2 snapshot's {len(false_at_r2)} unsaturated"
    )


def test_this_module_reads_only_the_fixtures_it_names() -> None:
    """Every JSON this module loads is declared — bar the round-3 end state.

    ``tests/test_contract.py`` proves each declared fixture resolves;
    this proves the dependency runs the other way too: nothing under
    the round's tree is read that the suite has not declared, except
    ``datos/ronda3_resultados.json`` — the end state this module exists
    to back and ``instrument.harness.FIXTURES`` does not declare yet —
    and every path is a plain relative ``datos/`` path of the round.
    """
    undeclared = [relative for relative in MY_FIXTURES if relative not in FIXTURES]
    assert set(undeclared) <= {RONDA3}, undeclared
    for relative in MY_FIXTURES:
        path = Path(relative)
        assert not path.is_absolute(), relative
        assert ".." not in path.parts, relative
        assert path.parts and path.parts[0] == "datos", relative
