r"""Inter-coder agreement: the eleven figures of §3.5, §4 and §5 (TST-001 §6.3).

This module is the split of ``reproducir_estimaciones.py``'s two
``acuerdo entre codificadores`` blocks (Line 1 and Line 2) **plus** the
PORT of the round's ``fiabilidad.py`` (delivered corpus, RND-001)
(its Line-2 alphas are three of the assertions here), merged into one
module as the port plan prescribes. Every figure is backed by the
sentence that prints it in ``main.tex`` — the anchor convention of
``tests/README.md``: a test regexes the figure (and the sample size,
where the manuscript states one) out of the manuscript, recomputes the
alpha from the shipped pairs with ``instrument.harness.
krippendorff_alpha``, and asserts parsed == computed. No round script is
imported; the pair builders below are the copy of the round's algorithm
the contract allows, and assertions live only in this file.

===============================  ==========================  =====================================
figure as main.tex prints it     pairs (fixture)             anchor
===============================  ==========================  =====================================
``\alpha=0.90``, n = 170        L1 blind ↔ blind, class     §4.1 ``… agreement $\alpha=0.90$; Table``
                                                              §5 ``reliable in Line~1``
``\alpha=0.65``, n = 21         L1 metaphysical, P vs ¬P    footnote of ``tab:dimensiones`` (line 390)
                                                              §5 ``… metaphysical dimension``
``0.76`` (first Line-1 pass)    L1 first pass ↔ blind       §3.5 ``Coders and artificial…``
``\alpha=0.75``, n = 417        L2 class, all pairs         §4.2 ``… agreement on the relevance class``
                                                              §5 ``Line~2 (relevance, …)``
``\alpha=0.69``                L2 use, both-R pairs        §4.3 CQ4 ``… on this criterion was``
                                                              §5 ``technique or structure``
``\alpha=0.58``                L2 side, both-R pairs       §4.3 CQ5 ``… was insufficient``
                                                              §5 ``side criterion (CQ5)``
``\alpha=0.61``, n = 500        L2 first pass ↔ blind       §3.5 ``… $\alpha=0.61$ in Line~2``
``\alpha=1``, n = 18            2nd coder, relevance        §5 ``reviewed 18 records``
``\alpha=0.15``, n = 9          2nd coder, use, both-R      §5 ``… on 9 records``
9 of 10 (toy agreement)         ``toy_codif_c{1,2}``        §5 ``re-coded 10 records and agreed on 9 of them``
8 of 13 (toy, title-only T)     ``toy_codif_c1``            §5 ``8 of the 13 technical records of the 50-record sample``
===============================  ==========================  =====================================

Honest note (TST-001 §4/§6): ``main.tex`` prints the sample size only
for n = 21, 18, 9, 10 and 13 — those tests parse it out of the sentence
and assert it equals the computed count. For ``\alpha=0.90``,
``\alpha=0.75`` and ``\alpha=0.61`` the manuscript states the alpha
without the number of paired records, so there is nothing to parse: the
test pins the fixture counts 170, 417 and 500 (the §3.5 subsamples,
18.4 % and 23.8 % of the blind samples — finding F5) as exact integers
and reports the missing printed n as a discrepancy of the manuscript,
never as a loosened assertion.
"""
from __future__ import annotations

import collections
import re

from instrument.harness import krippendorff_alpha, load_fixture, read_manuscript


# ---------------------------------------------------------------------------
# anchor convention: every figure is read out of main.tex with a regex
# ---------------------------------------------------------------------------


def _anchor(pattern: str) -> re.Match[str]:
    """The sentence of ``main.tex`` that carries the figure (the anchor).

    A rephrased sentence loses the match and the test fails here, which
    is what forces the anchor update in the same commit.
    """
    match = re.search(pattern, read_manuscript())
    assert match is not None, f"anchor missing from main.tex: {pattern!r}"
    return match


def _alpha(pairs) -> float:
    """Krippendorff's nominal alpha of ``pairs``, at the manuscript's precision."""
    value = krippendorff_alpha(pairs)
    assert value is not None, "alpha undefined for these pairs"
    return round(value, 2)


# ---------------------------------------------------------------------------
# Line 1 pairs: reproducir_estimaciones.py §"acuerdo entre codificadores"
# ---------------------------------------------------------------------------


def _linea1_por() -> dict[tuple[str, str], list]:
    """Blind codifications keyed by (record id, dimension), as the round builds them."""
    registros = load_fixture("datos/linea1_ciego/codificacion_ciega.json")["registros"]
    por: dict[tuple[str, str], list] = collections.defaultdict(list)
    for registro in registros:
        por[(registro["id"].split("/")[-1], registro["dimension"])].append(registro)
    return por


def _linea1_pares() -> list[tuple[dict, dict]]:
    """The 170 pairs of ``l1_fiabilidad_agente4.json`` against the blind coding."""
    por = _linea1_por()
    fiables = load_fixture("datos/linea1_ciego/l1_fiabilidad_agente4.json")
    return [(por[(f["id"], f["dimension"])][0], f) for f in fiables]


def _linea1_primera_pares() -> list[dict]:
    """The blind records of ``lista_recodificacion_l1.json`` (first pass ↔ blind)."""
    por = _linea1_por()
    lista = load_fixture("datos/linea1_ciego/lista_recodificacion_l1.json")
    return [por[(l["id"], l["dimension"])][0] for l in lista]


def _toy() -> tuple[list[dict], list[dict]]:
    """The two toy-model codings of the cross-query (codifier 1 and 2)."""
    primera = load_fixture("datos/linea1_ciego/toy/toy_codif_c1.json")
    segunda = load_fixture("datos/linea1_ciego/toy/toy_codif_c2.json")
    return primera, segunda


# ---------------------------------------------------------------------------
# Line 2 pairs: reproducir_estimaciones.py §"acuerdo" + PORT of fiabilidad.py
# ---------------------------------------------------------------------------


def _linea2_recod() -> dict:
    """``recod_S_A`` + ``recod_S_B`` indexed by ``indice`` (fiabilidad.py ``Sidx``)."""
    recod = load_fixture("datos/linea2/registro/recod_S_A.json") + load_fixture(
        "datos/linea2/registro/recod_S_B.json"
    )
    return {r["indice"]: r for r in recod}


def _linea2_pares() -> list[tuple[dict, dict]]:
    """The 417 pairs of ``fiabilidad_agente5.json`` against the blind L2 coding."""
    muestras = load_fixture("datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json")
    indice = _linea2_recod()
    pares = []
    for f in load_fixture("datos/linea2/registro/fiabilidad_agente5.json"):
        otro = muestras[f["pos"]] if f["origen"] == "muestras" else indice[f["pos"]]
        pares.append((otro, f))
    return pares


def _linea2_primera_pares() -> list[tuple[dict, dict]]:
    """The 500 pairs of ``lista_recodificacion_S.json`` (first pass ↔ blind)."""
    registros = load_fixture("datos/linea2/codificacion_l2.json")["registros"]
    lista = load_fixture("datos/linea2/registro/lista_recodificacion_S.json")
    indice = _linea2_recod()
    ci = {(r["relacion"], r["id"], r["ronda"]): r for r in registros}
    return [
        (ci[(l["item"].replace("rel:", ""), l["id"], l["ronda"])], indice[l["indice"]])
        for l in lista
    ]


def _linea2_codificador2_pares() -> list[tuple[dict, dict]]:
    """The 18 pairs of the second coder of §5 (methods + section 20, 1 Nov)."""
    idx: dict[str, dict] = {}
    for fuente in (
        "datos/linea2/registro/codif_metodos_teorias_2026-11-01.json",
        "datos/linea2/registro/codif_sec20_2026-11-01.json",
        "datos/linea2/registro/codif_metodos_incremento_ms_2026-11-01.json",
    ):
        for registro in load_fixture(fuente):
            idx.setdefault(registro["id"], registro)
    c2 = load_fixture("datos/linea2/registro/fiabilidad_2026-11-01_codificador2.json")
    return [(idx[c["id"]], c) for c in c2]


def _ambos_R(pares: list[tuple[dict, dict]]) -> list[tuple[dict, dict]]:
    """The pairs both coders called relevant (side and use are coded only there)."""
    return [(a, b) for a, b in pares if a["clase"] == b["clase"] == "R"]


# ---------------------------------------------------------------------------
# the assertions
# ---------------------------------------------------------------------------


def test_linea1_acuerdo_ciego_alpha_090():
    """§4.1 and §5: α = 0.90 over the 170 blind-on-blind pairs of Line 1."""
    pares = _linea1_pares()
    # main.tex prints the alpha without its sample size: pin the fixture count.
    assert len(pares) == 170
    computed = _alpha([(a["clase"], b["clase"]) for a, b in pares])
    for match in (
        _anchor(r"inter-coder agreement \$\\alpha=([0-9.]+)\$; Table~\\ref\{tab:dimensiones\}"),
        _anchor(r"agreement is reliable in Line~1 \(\$\\alpha=([0-9.]+)\$\)"),
    ):
        assert float(match.group(1)) == computed


def test_linea1_metafisica_alpha_065_sobre_21_registros():
    """Footnote of tab:dimensiones and §5: α = 0.65 on 21 metaphysical records."""
    pares = [(a, b) for a, b in _linea1_pares() if b["dimension"] == "metafisica"]
    computed = _alpha([(a["clase"] == "P", b["clase"] == "P") for a, b in pares])
    for match in (
        _anchor(r"its inter-coder agreement was \$\\alpha=([0-9.]+)\$ on (\d+) records"),
        _anchor(r"metaphysical dimension \(\$\\alpha=([0-9.]+)\$, on (\d+) records\)"),
    ):
        assert float(match.group(1)) == computed
        assert len(pares) == int(match.group(2)) == 21


def test_linea1_primera_clasificacion_alpha_076():
    """§3.5: the discarded first pass of Line 1 agrees with the blind coding at 0.76."""
    pares = _linea1_primera_pares()
    computed = _alpha([(r["clase"], r["clase_claude"]) for r in pares])
    match = _anchor(
        r"agreement with the blind coding was \$\\alpha=([0-9.]+)\$ in Line~2"
        r" and \$([0-9.]+)\$ in Line~1"
    )
    assert float(match.group(2)) == computed


def test_linea2_clase_alpha_075():
    """§4.2 and §5: α = 0.75 on the class over the 417 pairs of Line 2."""
    pares = _linea2_pares()
    # main.tex prints the alpha without its sample size: pin the fixture count.
    assert len(pares) == 417
    computed = _alpha([(a["clase"], b["clase"]) for a, b in pares])
    for match in (
        _anchor(r"per stratum, coded blind \(agreement on the relevance class \$\\alpha=([0-9.]+)\$\)"),
        _anchor(r"Line~2 \(relevance, \$\\alpha=([0-9.]+)\$; technique or structure"),
    ):
        assert float(match.group(1)) == computed


def test_linea2_uso_alpha_069():
    """§4.3 CQ4 and §5: α = 0.69 on use as technique or structure."""
    pares = _ambos_R(_linea2_pares())
    computed = _alpha([(a["uso"], b["uso"]) for a, b in pares])
    for match in (
        _anchor(
            r"Inter-coder agreement on this criterion was \$\\alpha=([0-9.]+)\$,"
            r" so the result is provisional"
        ),
        _anchor(r"technique or structure, \$\\alpha=([0-9.]+)\$\); the side criterion"),
    ):
        assert float(match.group(1)) == computed


def test_linea2_lado_alpha_058():
    """§4.3 CQ5 and §5: α = 0.58 on the side criterion, insufficient."""
    pares = _ambos_R(_linea2_pares())
    computed = _alpha([(a["lados"], b["lados"]) for a, b in pares])
    for match in (
        _anchor(
            r"Inter-coder agreement on this criterion was insufficient"
            r" \(\$\\alpha=([0-9.]+)\$\), so it is not reported as a result"
        ),
        _anchor(
            r"side criterion \(CQ5\) did not reach sufficient agreement"
            r" \(\$\\alpha=([0-9.]+)\$\) and is not reported"
        ),
    ):
        assert float(match.group(1)) == computed


def test_linea2_primera_clasificacion_alpha_061():
    """§3.5: the discarded first pass of Line 2 agrees with the blind coding at 0.61."""
    pares = _linea2_primera_pares()
    # main.tex prints the alpha without its sample size: pin the fixture count.
    assert len(pares) == 500
    computed = _alpha([(a["clase"], b["clase"]) for a, b in pares])
    match = _anchor(
        r"agreement with the blind coding was \$\\alpha=([0-9.]+)\$ in Line~2"
        r" and \$([0-9.]+)\$ in Line~1"
    )
    assert float(match.group(1)) == computed


def test_linea2_codificador2_pertinencia_alpha_1():
    """§5: the second coder reviewed 18 records; the relevance codes coincided in all (α = 1)."""
    pares = _linea2_codificador2_pares()
    computed = _alpha([(a["clase"] == "R", b["clase"] == "R") for a, b in pares])
    match = _anchor(
        r"a second coder reviewed (\d+) records: the relevance codes coincided in all of them"
        r" \(\$\\alpha=([0-9.]+)\$\)"
    )
    assert len(pares) == int(match.group(1)) == 18
    assert float(match.group(2)) == computed


def test_linea2_codificador2_uso_alpha_015():
    """§5: on the same 18 records, use as technique/structure (9 both-R) α = 0.15."""
    pares = _ambos_R(_linea2_codificador2_pares())
    computed = _alpha([(a["uso"], b["uso"]) for a, b in pares])
    match = _anchor(
        r"use as technique or structure did not reach agreement"
        r" \(\$\\alpha=([0-9.]+)\$, on (\d+) records\)"
    )
    assert len(pares) == int(match.group(2)) == 9
    assert float(match.group(1)) == computed


def test_toy_acuerdo_segundo_codificador_9_de_10():
    """§5: the second coder re-coded 10 records of the toy cross-query and agreed on 9."""
    primera, segunda = _toy()
    por_id = {r["id"]: r for r in primera}
    computed = (sum(por_id[r["id"]]["clase"] == r["clase"] for r in segunda), len(segunda))
    match = _anchor(r"second coder re-coded (\d+) records and agreed on (\d+) of them")
    assert computed == (int(match.group(2)), int(match.group(1)))


def test_toy_tecnicos_clasificados_solo_titulo_8_de_13():
    """§5: 8 of the 13 technical toy records were classified from the title alone."""
    primera, _segunda = _toy()
    computed = (
        sum(r["clase"] == "T" and r["solo_titulo"] for r in primera),
        sum(1 for r in primera if r["clase"] == "T"),
    )
    match = _anchor(
        r"(\d+) of the (\d+) technical records of the 50-record sample were classified"
        r" from the title alone"
    )
    assert computed == (int(match.group(1)), int(match.group(2)))
