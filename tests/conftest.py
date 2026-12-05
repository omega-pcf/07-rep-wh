"""pytest configuration for the suite of the manuscript.

One hook, and it exists for the ``section`` contract test: collection
stashes every collected item on the config, so
``tests/test_contract.py`` can check the manuscript's ``\\testref{...}``
anchors against the real suite without a second collection run
(pattern: ``05-granularity/tests/conftest.py`` — the count audits there
read the same stash).

Nothing else lives here. The shared numbers and the readers,
computations and fixture loader belong to the importable package
``tests/src/instrument`` (``pythonpath`` is declared in
``pyproject.toml``), and no helper there asserts or prints.
"""
from __future__ import annotations


def pytest_collection_modifyitems(config, items):
    """Stash the collected items for the contract test.

    Collection is complete before any test runs, so no ordering is
    needed; the attribute is read through ``request.config``.
    """
    config._instrument_items = items
