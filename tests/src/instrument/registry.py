"""The sample registry of the round, read once and keyed by its own ids.

Both Line-2 modules ask the same three questions of the same file — which
journal corpus a key covers, which records were coded for it, and which
strata the registry searched for it — so they are answered here once
instead of twice. A key is the registry's own: a relation's item, or
``sec:<code>`` for an MSC2020 section; ``sec:20`` is the recoded section.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Any

from instrument.harness import load_fixture

TOTALS_REL = "datos/linea2/registro/lista_muestras.json"
CODING_REL = "datos/linea2/registro/codificacion_l2_muestras_2026-10-30.json"
SEC20_REL = "datos/linea2/registro/codif_sec20_2026-11-01.json"


def journal_totals() -> dict[tuple[str, str], int]:
    """``(item, stratum) -> journal corpus`` of the sample registry.

    The round keeps the entries without ``ronda``: the blind samples and
    the censuses, not the verification rounds.
    """
    totals: dict[tuple[str, str], int] = {}
    for entry in load_fixture(TOTALS_REL):
        if "ronda" not in entry:
            totals[(entry["item"], entry["estrato"])] = entry["total_revista"]
    return totals


def samples() -> dict[tuple[str, str], list[dict[str, Any]]]:
    """``(item, stratum) -> coded records``, with section 20 recoded."""
    coded: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in load_fixture(CODING_REL):
        coded[(record["item"], record["estrato"])].append(record)
    for estrato in ("S", "BH"):
        coded[("sec:20", estrato)] = [
            record
            for record in load_fixture(SEC20_REL)
            if record["estrato"] == estrato
        ]
    return coded


TOTALS = journal_totals()
SAMPLES = samples()


def strata(key: str) -> list[tuple[int, int, int]]:
    """The ``(N, pertinent, n)`` strata the registry holds for a key."""
    found: list[tuple[int, int, int]] = []
    for estrato in ("S", "BH"):
        slot = (key, estrato)
        if slot in TOTALS:  # a stratum the registry does not search: none
            records = SAMPLES.get(slot, [])
            found.append(
                (
                    TOTALS[slot],
                    sum(record["clase"] == "R" for record in records),
                    len(records),
                )
            )
    return found
