"""The ``instrument`` support package of the suite (import root:
``tests/src``, declared by ``pythonpath`` in ``pyproject.toml``).

``instrument.constants`` holds the neutral shared numbers,
``instrument.harness`` the readers, the fixture loader and the three
computations, and ``instrument.cells`` the table-cell and row helpers
the claim modules parse the same way; none of the three asserts and
none prints — the claim tests own the assertions.
"""
from __future__ import annotations

from instrument.constants import (
    BASE_ALL,
    BASE_JOURNAL,
    N_SECTIONS,
    SAMPLE_MAX,
    SAMPLE_MID,
    SAMPLE_MIN,
    SEED,
    TOL_ROUND,
    Z,
)

__all__ = [
    "BASE_ALL",
    "BASE_JOURNAL",
    "N_SECTIONS",
    "SAMPLE_MAX",
    "SAMPLE_MID",
    "SAMPLE_MIN",
    "SEED",
    "TOL_ROUND",
    "Z",
]
