r"""Backs the Line-1 cross-queries of §4.1: the sample of 20 of
``$S\wedge U\wedge R$`` and its breakdown 2 / 3 / 10 / 5 that resolves to
«about 4 relevant works», the «38 of the 1,284» cross-query with its
3.0 %, and the toy-model figures «178 (144–204)» and «5 (1–26)»
(TST-001 §3; README's ``test_cruces_l1`` row).

The manuscript states all of them in the §4.1 paragraph «Third level:
the status of mathematics as representation is marginal», and repeats
the CQ1 estimate and both toy figures as cells (plus the footnote) of
``\label{tab:dimensiones}``. Each test regexes the sentence (or the
cell) out of ``main.tex`` and asserts the parsed figure equals the value
it computes from the round's shipped JSON, under the round's own rules:

* breakdown — ``reproducir_estimaciones.py`` line 95: a record of the
  sample counts as ``P`` when its class is ``P``, as ``parcial`` when it
  is flagged partial, otherwise by its class; that is the sentence's
  problem / partially / in passing / speculative;
* estimate and interval — §3.5 «the total of the stratum times the
  relevant proportion of its sample, with a 95 % Wilson interval»:
  ``round(N * p / n)`` and the two rounded bounds ``round(N * w)``,
  i.e. ``instrument.harness.stratified_estimate``, the port of the
  round's ``estrato()`` / ``item()``. The round compares these figures
  exactly (``comprobar(..., tol=0)``, lines 96–107), so every assertion
  here is an exact integer equality even where the prose says «about»;
* the share — line 101: ``round(100 * 38 / 1284, 1)`` = 3.0, printed
  with one decimal.

Fixtures (paths relative to ``tests/fixtures``, read in place through
``load_fixture``; all declared in ``instrument.harness.FIXTURES``):

* ``datos/linea1_ciego/pc1_ciego.json`` — the blind coding of the
  sample ``pc1_n20`` (20 records) and of ``top25_citados`` (25);
* ``datos/pc1_final.json`` — the cross-query counts
  ``S_U.revista = 1284`` and ``S_U_R.revista = 38`` (TST-001 §5 F4:
  «the manuscript's numbers come from ``ronda1_resultados.json`` … and
  ``pc1_final.json`` (… 1284/6508, 38/385 …), which are the fixtures the
  tests must use»). ``datos/ronda1_resultados.json`` is declared and
  resolves, but it carries no ``S∧U`` total — its only ``1284``
  occurrences are abstract word positions — so no assertion here reads
  it;
* ``datos/linea1_ciego/toy/registro_toy_2026-11-03.json`` — the stratum
  total ``S_T_journal = 247`` and the sample of 50 (``seed`` 7);
* ``datos/linea1_ciego/toy/toy_codif_c1.json`` — the blind coding of
  those 50 (``U`` 36, ``T`` 13, ``P`` 1). ``toy_codif_c2.json`` backs
  the agreement figures of the same toy sample (9/10 and 8/13), which
  README assigns to ``test_acuerdos``; this module does not assert them.

Local helpers (the harness does not export them): ``_figure``, the
printed figure of a token — a word («two») or digits with thousands
separators («1,284») — a shape only this module anchors on. The
estimate and interval cells of ``tab:dimensiones`` are parsed by
``instrument.cells.estimate_cell`` / ``interval_cell`` (the pair
``test_relaciones`` parses the same way), which raise ``ValueError`` on
a cell of the wrong shape and never assert.
"""
from __future__ import annotations

import collections
import re

from instrument.cells import estimate_cell as _estimate_cell
from instrument.cells import interval_cell as _interval_cell
from instrument.harness import load_fixture, read_manuscript, row, stratified_estimate

TABLE = "tab:dimensiones"

# Fixtures, all relative to tests/fixtures and all declared in FIXTURES.
PC1_REL = "datos/linea1_ciego/pc1_ciego.json"
PC1_FINAL_REL = "datos/pc1_final.json"
TOY_REGISTRO_REL = "datos/linea1_ciego/toy/registro_toy_2026-11-03.json"
TOY_CODIF_REL = "datos/linea1_ciego/toy/toy_codif_c1.json"

# Anchor grammar of §4.1: every figure sits between fixed words of its
# sentence, so a rephrased sentence fails here. The four breakdown words
# of the sample sentence are English numerals; the share keeps its
# printed decimal; the toy figures print `lo--hi` inside parentheses.
_CQ1 = re.compile(
    r"journal articles of \$S\\wedge U\\wedge R\$ are (?P<sur>\d+) of the"
    r" (?P<su>[\d,]+) of \$S\\wedge U\$ \((?P<pct>[\d.]+)\\%\)"
)
_SAMPLE = re.compile(
    r"In a random sample of (?P<n>\d+) of them,"
    r" (?P<problem>\w+) treat the relation between mathematics and physics"
    r" as a problem,"
    r" (?P<partial>\w+) treat it partially,"
    r" (?P<passing>\w+) use the terms in passing,"
    r" and (?P<speculative>\w+) are speculative frameworks\."
    r" Scaling up, about (?P<estimate>\d+) relevant works in journals"
)
_TOP25 = re.compile(
    r"Those same (?P<relevant>\w+) are the only relevant ones"
    r" among the (?P<top>\d+) most cited"
)
_TOY = re.compile(
    r"of the (?P<n>\d+) journal articles of the base corpus that name a"
    r" toy model, about (?P<use>\d+) \((?P<use_lo>\d+)--(?P<use_hi>\d+)\)"
    r" build or use one, and about (?P<study>\d+)"
    r" \((?P<study_lo>\d+)--(?P<study_hi>\d+)\)"
    r" treat the toy model as an object of study"
)
_TOY_FOOTNOTE = re.compile(
    r"In addition, about (?P<use>\d+) \((?P<use_lo>\d+)--(?P<use_hi>\d+)\)"
    r" build or use a toy model"
)

# The cells of tab:dimensiones the cross-queries own: `$\sim$4`, `1--11`
# — parsed by instrument.cells, the pair test_relaciones reads the same way.

# English numerals of the sample sentence (main.tex prints them as words).
_WORDS = {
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
}


def _figure(token: str) -> int:
    """The printed figure of a token: ``two`` -> 2, ``1,284`` -> 1284."""
    token = token.replace(",", "").strip()
    if token.isdigit():
        return int(token)
    try:
        return _WORDS[token]
    except KeyError:
        raise ValueError(f"not a printed figure: {token!r}") from None


def _sentence(pattern: re.Pattern) -> re.Match:
    """The single manuscript sentence ``pattern`` anchors on.

    A missing or duplicated anchor is a finding, so the caller asserts
    on the match; this helper only reports the shape of the failure.
    """
    matches = list(pattern.finditer(read_manuscript()))
    if len(matches) != 1:
        raise ValueError(
            f"{pattern.pattern[:40]!r} matched {len(matches)} sentences of main.tex"
        )
    return matches[0]


def _pc1_sample(muestra: str) -> list[dict]:
    """The records of ``pc1_ciego.json`` drawn under the label ``muestra``."""
    return [r for r in load_fixture(PC1_REL) if r["muestra"] == muestra]


def _breakdown(sample: list[dict]) -> dict[str, int]:
    """The four buckets of the sample sentence.

    reproducir_estimaciones.py line 95: ``P`` when the class is ``P``,
    ``parcial`` when the record is flagged partial, otherwise the class
    itself — the sentence's problem / partially / in passing /
    speculative.
    """
    counts = collections.Counter(
        "P"
        if r["clase"] == "P"
        else "parcial"
        if r.get("parcial")
        else r["clase"]
        for r in sample
    )
    return {
        "problem": counts["P"],
        "partial": counts["parcial"],
        "passing": counts["T"],
        "speculative": counts["N"],
    }


def _toy_stratum() -> tuple[int, list[dict], int]:
    """The stratum total ``S_T_journal``, its coded sample, and the size
    the registry states for it.

    The registry states the sample the round drew (``muestra.sample``,
    ``seed`` 7); the coding file carries it as its own length, and the
    round takes ``n = len(T1)`` (line 103). Both must name the sample
    the manuscript's «of the 247 journal articles» rests on — the caller
    asserts that.
    """
    registro = load_fixture(TOY_REGISTRO_REL)
    sample = load_fixture(TOY_CODIF_REL)
    total = registro["conteos"]["S_T_journal"]["total"]
    return total, sample, registro["muestra"]["sample"]


def test_sample_of_20_breaks_down_into_two_three_ten_five():
    r"""§4.1: «In a random sample of 20 of them, two … three … ten … five»."""
    printed = _sentence(_SAMPLE)
    sample = _pc1_sample("pc1_n20")
    computed = {"n": len(sample), **_breakdown(sample)}
    parsed = {key: _figure(printed.group(key)) for key in computed}
    assert parsed == computed, (parsed, computed)


def test_sample_resolves_to_about_four_relevant_works():
    r"""§4.1's «about 4 relevant works» = round(38 * 2 / 20), and the row prints it."""
    printed = _sentence(_SAMPLE)
    counts = load_fixture(PC1_FINAL_REL)["conteos"]
    stratum_total = counts["S_U_R"]["revista"]
    sample = _pc1_sample("pc1_n20")
    relevant = _breakdown(sample)["problem"]
    # §3.5: total of the stratum × relevant proportion of the sample, with
    # a 95 % Wilson interval; reproducir_estimaciones.py lines 97–98
    # compare round(N * p / n) and the rounded bounds exactly (tol=0).
    estimate, lower, upper = stratified_estimate(
        [(stratum_total, relevant, len(sample))]
    )
    assert _figure(printed.group("estimate")) == estimate
    # The same figure and its interval as the tab:dimensiones cell.
    cells = row(TABLE, r"Representation and unification")
    assert cells is not None, "the CQ1 row of tab:dimensiones is missing"
    assert _estimate_cell(cells[1], TABLE) == estimate
    assert _interval_cell(cells[2], TABLE) == (lower, upper)


def test_s_u_r_is_38_of_1284_a_3_0_percent_share():
    r"""§4.1: «are 38 of the 1,284 of $S\wedge U$ (3.0\%)»."""
    printed = _sentence(_CQ1)
    counts = load_fixture(PC1_FINAL_REL)["conteos"]
    s_u_r = counts["S_U_R"]["revista"]
    s_u = counts["S_U"]["revista"]
    assert _figure(printed.group("sur")) == s_u_r
    assert _figure(printed.group("su")) == s_u
    # reproducir_estimaciones.py line 101: round(100 * 38 / 1284, 1),
    # printed with the one decimal the sentence carries.
    assert float(printed.group("pct")) == round(100 * s_u_r / s_u, 1)


def test_the_25_most_cited_hold_only_the_two_relevant():
    r"""§4.1: «Those same two are the only relevant ones among the 25 most cited»."""
    printed = _sentence(_TOP25)
    top = _pc1_sample("top25_citados")
    assert _figure(printed.group("relevant")) == sum(
        r["clase"] == "P" for r in top
    )
    assert _figure(printed.group("top")) == len(top)


def test_toy_models_build_or_use_178_144_204():
    r"""§4.1 and the tab:dimensiones footnote: «about 178 (144–204) build or use one»."""
    sentence = _sentence(_TOY)
    footnote = _sentence(_TOY_FOOTNOTE)
    stratum_total, sample, stated_sample = _toy_stratum()
    assert stated_sample == len(sample), "the registry and the coding disagree on n"
    counts = collections.Counter(r["clase"] for r in sample)
    # Same rule as CQ1 over the stratum S∧"toy model" in journals:
    # round(N * p / n) with the rounded Wilson bounds (lines 106–107).
    estimate, lower, upper = stratified_estimate(
        [(stratum_total, counts["U"], len(sample))]
    )
    assert _figure(sentence.group("n")) == stratum_total
    for match in (sentence, footnote):
        assert _figure(match.group("use")) == estimate
        assert _figure(match.group("use_lo")) == lower
        assert _figure(match.group("use_hi")) == upper


def test_toy_models_as_an_object_of_study_5_1_26():
    r"""§4.1 and the tab:dimensiones row: «about 5 (1–26) treat … as an object of study»."""
    printed = _sentence(_TOY)
    stratum_total, sample, stated_sample = _toy_stratum()
    assert stated_sample == len(sample), "the registry and the coding disagree on n"
    counts = collections.Counter(r["clase"] for r in sample)
    estimate, lower, upper = stratified_estimate(
        [(stratum_total, counts["P"], len(sample))]
    )
    assert _figure(printed.group("n")) == stratum_total
    assert _figure(printed.group("study")) == estimate
    assert _figure(printed.group("study_lo")) == lower
    assert _figure(printed.group("study_hi")) == upper
    # The same figures as the tab:dimensiones cells: estimate, interval
    # and the Terms column that names the stratum total.
    cells = row(TABLE, r"Toy models")
    assert cells is not None, "the toy row of tab:dimensiones is missing"
    assert _estimate_cell(cells[1], TABLE) == estimate
    assert _interval_cell(cells[2], TABLE) == (lower, upper)
    assert _figure(cells[4]) == stratum_total
