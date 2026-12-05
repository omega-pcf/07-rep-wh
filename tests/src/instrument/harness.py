r"""Shared readers and computations of the claim tests (TST-001 §3).

No helper here asserts or prints: assertions live in the tests, and the
suite's contract is values, not stdout — the line 02-odd-zeta's harness
states and this suite keeps. What lives here:

* ``REPO_ROOT`` / ``MAIN_TEX`` / ``FIXTURES_DIR`` — where the manuscript
  and the round's shipped data are;
* ``read_manuscript()`` — the text of ``main.tex``, the only manuscript
  the suite anchors on (the Spanish ``articulo1_planteamiento_v1.tex``
  is not a dependency of the port);
* ``table_rows(label)`` / ``row(label, key)`` — the rows of the table
  that carries ``\label{...}``, cells kept as raw TeX: each test
  regexes the figure it needs out of the cell (the anchor convention);
* ``load_fixture(relative)`` — a shipped JSON of the fixture tree read in
  place, plus ``FIXTURES``, the list of those the batch-1 claim tests
  read, so ``tests/test_contract.py`` can prove they resolve;
* the three computations the round's scripts own and the port copies:
  ``wilson`` and ``krippendorff_alpha`` (reproducir_estimaciones.py,
  its ``wilson`` and ``alfa``) and ``stratified_estimate`` (its
  ``estrato``/``item``).

The four FIGURE scripts of the round are imported nowhere under
``tests/``: the writers belong to ``scripts/figures/``, and a test
parses the number it backs out of ``main.tex`` instead.
"""
from __future__ import annotations

import collections
import json
import math
import re
import unicodedata
from pathlib import Path
from typing import Any, Iterable

from instrument.constants import Z

REPO_ROOT = Path(__file__).resolve().parents[3]
MAIN_TEX = REPO_ROOT / "main.tex"
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"

# The shipped JSON the claim tests read in place, copied byte-for-byte
# from the received round (RND-001): each path is relative to
# tests/fixtures/, and
# tests/test_contract.py fails if one of them stops resolving. Tests read
# these files as committed data; no round script is ever executed.
FIXTURES: tuple[str, ...] = (
    # corpus and query sizes (§4.1, tab:consultas, the URL grammar)
    "consultas_openalex.json",
    "consultas_openalex_2026-10-29.json",
    "datos/ronda1_resultados.json",
    "datos/pc1_final.json",
    # Line 1 blind coding: tab:dimensiones, tab:periodos, status, S∧U∧R, S∧T
    "datos/linea1_ciego/codificacion_ciega.json",
    "datos/linea1_ciego/rondaC_resultados_ciego.json",
    "datos/linea1_ciego/pc1_ciego.json",
    "datos/linea1_ciego/toy/toy_codif_c1.json",
    "datos/linea1_ciego/toy/toy_codif_c2.json",
    "datos/linea1_ciego/toy/registro_toy_2026-11-03.json",
    "datos/linea1_ciego/series_periodos_metodo.json",
    "datos/linea1_ciego/final_series_lugares_ciego.json",
    # Line 1 agreement (α = 0.90 / 0.65 / 0.76)
    "datos/linea1_ciego/l1_fiabilidad_agente4.json",
    "datos/linea1_ciego/lista_recodificacion_l1.json",
    # saturation (§3.4, the caption claim and finding F1/F2)
    "datos/codificacion.json",
    "datos/ronda2_resultados.json",
    "datos/saturacion_r2.json",
    "datos/ronda3_resultados.json",
    # Line 2 coding, samples, censuses and the registries of A.2
    "datos/linea2/codificacion_l2.json",
    "datos/linea2/l2_separaciones_precisas.json",
    "datos/linea2/l2_amplitudes_periodos_r1.json",
    "datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json",
    "datos/linea2/registro/lista_muestras.json",
    "datos/linea2/registro/codif_sec20_2026-11-01.json",
    "datos/linea2/registro/codif_lote_6.json",
    "datos/linea2/registro/codif_metodos_teorias_2026-11-01.json",
    "datos/linea2/registro/codif_metodos_incremento_ms_2026-11-01.json",
    "datos/linea2/registro/consultas_openalex_l2_2026-10-30.json",
    "datos/linea2/registro/definicion_consultas_l2.json",
    "datos/linea2/registro/_res_S_raw.json",
    "datos/linea2/registro/_res_BH_raw.json",
    "datos/linea2/registro/estimaciones_muestras_2026-10-30.json",
    # Line 2 agreement (α = 0.75 / 0.69 / 0.58 / 0.61 / 1 / 0.15)
    "datos/linea2/registro/fiabilidad_agente5.json",
    "datos/linea2/registro/recod_S_A.json",
    "datos/linea2/registro/recod_S_B.json",
    "datos/linea2/registro/lista_recodificacion_S.json",
    "datos/linea2/registro/fiabilidad_2026-11-01_codificador2.json",
)


def read_manuscript() -> str:
    """The text of main.tex, the one manuscript the suite anchors on."""
    return MAIN_TEX.read_text(encoding="utf-8")


_TABLE_ENVIRONMENTS = ("table", "tabular", "longtable")


def _table_body(tex: str, label: str) -> str | None:
    """Source of the environment that carries ``\\label{label}``.

    ``tab:dimensiones`` and friends put the label in the caption of a
    ``table`` whose body opens after it; ``tab:territorio`` and
    ``tab:consultas`` put it inside the ``longtable`` itself. Returns
    ``None`` when the label is not in the manuscript.
    """
    at = tex.find(r"\label{%s}" % label)
    if at < 0:
        return None
    opened = [
        (match.start(), match.group(1))
        for match in re.finditer(
            r"\\begin\{(%s)\}" % "|".join(_TABLE_ENVIRONMENTS), tex[:at]
        )
    ]
    if not opened:
        return None
    start, environment = opened[-1]
    if environment == "table":
        close = tex.find(r"\end{table}", at)
        window = tex[at:] if close < 0 else tex[at:close]
        after = re.search(r"\\begin\{(tabular|longtable)\}", window)
        if after is not None:
            start, environment = at + after.start(), after.group(1)
        else:  # caption written after the body: look inside the float
            before = re.search(r"\\begin\{(tabular|longtable)\}", tex[start:at])
            if before is None:
                return None
            start, environment = start + before.start(), before.group(1)
    end = tex.find(r"\end{%s}" % environment, start)
    if end < 0:
        return None
    return tex[start:end]


def table_rows(label: str) -> list[list[str]]:
    r"""Rows of the table that carries ``\label{label}``.

    A row is one physical line of the body that contains a cell
    separator and ends at its ``\\`` terminator (main.tex writes one row
    per line), split on ``&``; the cells keep their raw TeX — ``$\sim$``,
    ``95\%`` and all — because each test regexes the figure it needs out
    of the cell. Rule lines (``\toprule``, ``\midrule`` …) and the
    ``\multicolumn`` group headers carry no ``&`` and are dropped;
    header rows are kept, the tests filter them. An unknown label
    returns an empty list — the caller asserts.
    """
    body = _table_body(read_manuscript(), label)
    if body is None:
        return []
    rows: list[list[str]] = []
    for line in body.splitlines():
        if "&" not in line:
            continue
        head = line.split(r"\\", 1)[0].strip()
        if head:
            rows.append([cell.strip() for cell in head.split("&")])
    return rows


def row(label: str, key: str) -> list[str] | None:
    """Cells of the first row of table ``label`` whose first cell matches
    the regex ``key``; ``None`` when no row matches (the caller asserts).
    """
    for cells in table_rows(label):
        if cells and re.search(key, cells[0]):
            return cells
    return None


def load_fixture(relative: str) -> Any:
    """Parsed JSON of a fixture the round ships, read in place.

    ``relative`` is a path relative to ``tests/fixtures`` (the declared ones
    are ``FIXTURES``); the file is committed data of the round, never a
    script's output produced at run time.
    """
    path = FIXTURES_DIR / relative
    return json.loads(path.read_text(encoding="utf-8"))


def wilson(p: int, n: int, z: float = Z) -> tuple[float, float]:
    """The 95 % Wilson interval of ``p`` successes in ``n`` trials.

    The interval reproducir_estimaciones.py computes per stratum; an
    empty sample contributes ``(0.0, 0.0)``, as the round defines it.
    """
    if n == 0:
        return (0.0, 0.0)
    ph = p / n
    d = 1 + z * z / n
    c = ph + z * z / (2 * n)
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def _label(value: Any) -> str:
    """The round's ``norm()``: case- and accent-insensitive comparison key."""
    text = str(value) if value is not None else ""
    return (
        unicodedata.normalize("NFKD", text.strip().lower())
        .encode("ascii", "ignore")
        .decode()
    )


def krippendorff_alpha(pairs: Iterable[tuple[Any, Any]]) -> float | None:
    """Krippendorff's nominal alpha over paired judgements.

    ``pairs`` is an iterable of ``(judgement_a, judgement_b)`` over the
    same units — the shape reproducir_estimaciones.py passes to its
    ``alfa()`` and the port copies: both orderings of every pair form
    the coincidence matrix, labels are compared through ``_label`` (the
    round normalises case and accents), and alpha is ``1 - D_o / D_e``
    with ``D_e`` taken over the pooled marginals. Returns ``None`` when
    the round's rule says the ratio is undefined (fewer than two
    coincidences, or no variation in the pooled labels) — the caller
    asserts what it needs of the value.
    """
    coincidences: collections.Counter[tuple[str, str]] = collections.Counter()
    for a, b in pairs:
        a, b = _label(a), _label(b)
        coincidences[(a, b)] += 1
        coincidences[(b, a)] += 1
    total = sum(coincidences.values())
    if total <= 1:
        return None
    marginals: collections.Counter[str] = collections.Counter()
    for (a, _b), count in coincidences.items():
        marginals[a] += count
    observed = sum(
        count for (a, b), count in coincidences.items() if a != b
    ) / total
    expected = sum(
        marginals[a] * marginals[b]
        for a in marginals
        for b in marginals
        if a != b
    ) / (total * (total - 1))
    if expected == 0:
        return None
    return 1 - observed / expected


def stratified_estimate(
    strata: Iterable[tuple[int | None, int, int | None]],
) -> tuple[int, int, int]:
    """Stratified estimate and its interval bounds, as the round computes them.

    ``strata`` is an iterable of ``(N, p, n)`` — the total of the
    stratum, the relevant records of its sample, the size of that
    sample; a census is marked by ``n is None`` (or ``N is None``, the
    shape reproducir_estimaciones.py passes:
    ``estrato(None, censo, censo=True)``), and its count is the stratum
    itself. Each sampled stratum contributes ``round(N * p / n)`` and
    the two rounded Wilson bounds (the manuscript prints integers), a
    census contributes its count to all three, and an empty sample
    contributes nothing: reproducir_estimaciones.py ``estrato()`` /
    ``item()``. Returns ``(estimate, lower, upper)``; the sum is not
    rounded again and nothing is asserted.
    """
    estimate = lower = upper = 0
    for total, pertinent, sample in strata:
        if total is None or sample is None:  # census: the count is the stratum
            estimate += pertinent
            lower += pertinent
            upper += pertinent
        elif sample:
            bounds = wilson(pertinent, sample)
            estimate += round(total * pertinent / sample)
            lower += round(total * bounds[0])
            upper += round(total * bounds[1])
    return estimate, lower, upper
