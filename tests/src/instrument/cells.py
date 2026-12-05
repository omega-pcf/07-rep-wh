r"""Table-cell and row helpers the claim tests share (TST-001 §3).

``instrument.harness`` reads the rows of a table and keeps every cell as
raw TeX — the anchor convention of ``tests/README.md``: each test
regexes the figure it needs out of the cell. The shapes more than one
claim module parses the *same* way live here, next to the harness:

* ``number(cell)`` — the plain grouped integer a cell prints
  (``58,996`` -> 58996); ``test_corpus_consultas`` and
  ``test_consultas_l2`` both read the ``All`` / ``Journal`` columns
  with it;
* ``estimate_cell(cell, table)`` / ``interval_cell(cell, table)`` — the
  ``$\sim$``-optional estimate and the ``lo--hi`` interval of a row;
  ``test_relaciones`` and ``test_cruces_l1`` parsed them with the same
  two regexes;
* ``row_in(rows, pattern, scope)`` — the one row of an already-read
  table whose first cell matches ``pattern`` (``harness.row`` finds the
  first match of a label and returns ``None``; this one demands
  exactly one match of an explicit row list and says so).

None of them asserts and none of them prints: a cell of the wrong
shape raises ``ValueError`` — the caller's own assertion never runs
against a misread figure — and what to do about a wrong figure stays
in the tests. Helpers that differ even slightly stay local to their
module on purpose: a figure grammar that accepts one more separator
(``test_territorio`` reads ``2\,805`` and ``---``), a failure reported
as ``AssertionError`` instead of ``ValueError``
(``test_periodos_estatus._integer```, ``test_cruces_l1._figure``),
or a sentence/paragraph shape only one module anchors on.
"""
from __future__ import annotations

import re

from instrument.harness import row

# The grammar of a plain grouped integer and of the estimate/interval
# cells of tab:relaciones and tab:dimensiones (the $ \sim $ prefix of an
# estimate is optional, the interval is `lo--hi`).
_GROUPED = re.compile(r"\d{1,3}(?:,\d{3})*")
_ESTIMATE = re.compile(r"(?:\$\\sim\$)?(\d+)")
_INTERVAL = re.compile(r"(\d+)--(\d+)")


def number(cell: str) -> int:
    """The integer a printed cell carries: ``58,996`` -> 58996.

    Raises ``ValueError`` when the cell is not a plain grouped integer,
    so a missing or reworded anchor fails loudly instead of skipping a
    figure.
    """
    text = cell.strip()
    if not _GROUPED.fullmatch(text):
        raise ValueError(f"not a printed integer: {cell!r}")
    return int(text.replace(",", ""))


def estimate_cell(cell: str, table: str) -> int:
    r"""The estimate of a cell (``$\sim$815``, ``17``, ``0``, ``38``).

    ``table`` names the table the cell belongs to, for the failure
    message only.
    """
    match = _ESTIMATE.fullmatch(cell)
    if match is None:
        raise ValueError(f"not an estimate cell of {table}: {cell!r}")
    return int(match.group(1))


def interval_cell(cell: str, table: str) -> tuple[int, int]:
    """The printed 95 % interval of a row (``642--1,113``).

    ``table`` names the table the cell belongs to, for the failure
    message only.
    """
    match = _INTERVAL.fullmatch(cell)
    if match is None:
        raise ValueError(f"not an interval cell of {table}: {cell!r}")
    return int(match.group(1)), int(match.group(2))


def row_in(rows: list[list[str]], pattern: str, scope: str = "rows") -> list[str]:
    """The one row of ``rows`` whose first cell matches ``pattern``.

    ``scope`` names the row set in the failure message (``'rows'``,
    ``'Line-2 rows'``). Fewer or more than one match raises
    ``ValueError``: a missing anchor and an ambiguous one are both
    findings, and neither may pass as a figure.
    """
    matches = [cells for cells in rows if re.search(pattern, cells[0])]
    if len(matches) != 1:
        raise ValueError(f"{pattern!r}: {len(matches)} matching {scope}")
    return matches[0]


def row_cells(table: str, row_key: str) -> list[str]:
    """The five cells of the row of ``table`` anchored at ``row_key``."""
    cells = row(table, row_key)
    if cells is None:
        raise ValueError(f"{table} has no row anchored at {row_key!r}")
    if len(cells) != 5:
        raise ValueError(f"{table} row {row_key!r} has {len(cells)} cells, not 5")
    return cells
