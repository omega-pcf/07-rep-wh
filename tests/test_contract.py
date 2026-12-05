r"""Contract between the suite, the manuscript and the repository layout.

This is the ``section`` marker of ``pyproject.toml`` — "contract test of
the suite's structure (references, figures, no-import)" — and it pins
four rules, each of them true of the repository today and re-checked on
every run:

1. **No test imports the round or a script.** The family contract says
   no test may import a script or anything under ``rounds/``. It is
   checked over ``sys.modules`` — what the run actually loaded, which
   catches a ``sys.path`` hack that pulls a round module in by bare
   name — and over the AST of every ``.py`` under ``tests/``, which
   catches what a later change could load, including
   ``importlib.import_module("rounds...")``.
2. **The figure writers live under ``scripts/figures/``.** The four
   FIGURE scripts of TST-001 §1.2 were dropped with the received round
   (RND-001); a copy of any of them in the tree may only be under
   ``scripts/figures/``.
   No other file of the tool tree may write a figure either —
   ``tests/`` is exempt from that savefig sweep because the ``figure``
   marker anticipates a test that renders one, but not from the
   writer-name check — and the registry directory itself must exist
   and hold a writer.
3. **The fixtures the harness loads resolve.** Every path in
   ``instrument.harness.FIXTURES`` stays inside ``tests/fixtures`` and
   parses as JSON: the claim tests read those files in place, so a
   renamed, dropped or truncated fixture must fail here first.
4. **Every ``\testref{...}`` of ``main.tex`` names a collected test.**
   The manuscript carries no testref yet (``docs/counts.md`` counts 0),
   so the check passes vacuously today and becomes real the moment
   batch 1 cites its tests; a citation is the tail of a pytest node id
   (a bare test name, or the name with its ``[param]``), resolved
   against the items stashed by the collection hook of
   ``tests/conftest.py``.
"""
from __future__ import annotations

import ast
import json
import os
import re
import sys
from pathlib import Path

import pytest

from instrument.harness import FIXTURES, FIXTURES_DIR, REPO_ROOT, read_manuscript

pytestmark = pytest.mark.section

TESTS_DIR = REPO_ROOT / "tests"
SCRIPTS_DIR = REPO_ROOT / "scripts"
ROUND_DIR = REPO_ROOT / "rounds"
FIGURES_DIR = SCRIPTS_DIR / "figures"

# Nothing outside the tool tree is swept: the delivered round is frozen
# data, the virtual environment and the build are not the repository's
# source. tests/ is exempt from the savefig sweep (the `figure` marker
# anticipates a test that renders one) but not from the writer-name
# check, and never from the import contract.
SWEEP_SKIP_DIRS = {".git", ".venv", "build", "node_modules", "__pycache__"}

# The four FIGURE scripts of TST-001 §1.2 (datos/figuras.py,
# datos/analisis.py, datos/generar_apendice.py,
# datos/generar_tabla_territorio.py).
FIGURE_WRITERS = (
    "figuras.py",
    "analisis.py",
    "generar_apendice.py",
    "generar_tabla_territorio.py",
)

FORBIDDEN_IMPORT_ROOTS = ("rounds", "scripts")
FORBIDDEN_LOADED_ROOTS = (ROUND_DIR, SCRIPTS_DIR)


def _walk_python_files():
    """Every ``.py`` of the repository, pruning the non-source trees."""
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        dirnames[:] = [d for d in dirnames if d not in SWEEP_SKIP_DIRS]
        for filename in filenames:
            if filename.endswith(".py"):
                yield Path(dirpath) / filename


def _import_violations(path: Path) -> list[str]:
    """Every import statement of ``path`` that reaches the round or a script."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    bad: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".", 1)[0] in FORBIDDEN_IMPORT_ROOTS:
                    bad.append(f"import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            head = (node.module or "").split(".", 1)[0]
            if head in FORBIDDEN_IMPORT_ROOTS:
                bad.append(f"from {node.module} import ...")
        elif isinstance(node, ast.Call):
            func = node.func
            name = (
                func.id
                if isinstance(func, ast.Name)
                else func.attr
                if isinstance(func, ast.Attribute)
                else None
            )
            if name in ("__import__", "import_module") and node.args:
                first = node.args[0]
                if isinstance(first, ast.Constant) and isinstance(first.value, str):
                    if first.value.split(".", 1)[0] in FORBIDDEN_IMPORT_ROOTS:
                        bad.append(f"{name}({first.value!r})")
    return bad


def test_no_test_module_imports_the_round_or_a_script():
    """AST sweep of tests/: zero imports that reach rounds/ or scripts/."""
    violations: dict[str, list[str]] = {}
    for path in sorted(TESTS_DIR.rglob("*.py")):
        if "__pycache__" in path.parts:
            continue
        found = _import_violations(path)
        if found:
            violations[str(path.relative_to(REPO_ROOT))] = found
    assert not violations, violations


def test_no_loaded_module_belongs_to_the_round_or_a_script():
    """sys.modules sweep: nothing under rounds/ or scripts/ was imported.

    The AST sweep sees what the source says; this sees what the run did,
    which is how a bare-name import behind a path hack is caught.
    """
    loaded: dict[str, str] = {}
    for name, module in list(sys.modules.items()):
        locations: list[str] = []
        filename = getattr(module, "__file__", None)
        if filename:
            locations.append(filename)
        else:  # namespace packages carry no __file__, only __path__
            locations.extend(getattr(module, "__path__", ()) or ())
        for location in locations:
            if not isinstance(location, str):
                continue
            path = Path(location).resolve()
            for root in FORBIDDEN_LOADED_ROOTS:
                if path.is_relative_to(root):
                    loaded[name] = str(path)
                    break
    assert not loaded, loaded


def test_the_figure_writers_live_under_scripts_figures():
    """scripts/figures/ is the registry of the figure writers.

    The four writers that came with the round were dropped with it
    (RND-001), so a copy of any of them in the tree may appear only
    under scripts/figures/; no other file of the tool tree writes a
    figure, and the registry directory itself exists and carries a
    writer — scripts/figures/ is empty of generators until a figure
    arrives, so the directory and its entry point are what can be pinned.
    """
    assert FIGURES_DIR.is_dir(), "scripts/figures/ is the figure-writer registry"
    assert any(
        path.is_file() for path in FIGURES_DIR.rglob("*.py")
    ), "scripts/figures/ holds no writer"

    strays: list[str] = []
    for path in _walk_python_files():
        relative = str(path.relative_to(REPO_ROOT))
        if path.name in FIGURE_WRITERS:
            # a copy of a round writer belongs to scripts/figures/
            if ROUND_DIR not in path.parents and FIGURES_DIR not in path.parents:
                strays.append(relative)
        elif (
            TESTS_DIR not in path.parents
            and ROUND_DIR not in path.parents
            and FIGURES_DIR not in path.parents
            and "savefig"
            in path.read_text(encoding="utf-8", errors="replace")
        ):
            # no other writer of the tool tree; tests/ is exempt because
            # the `figure` marker anticipates a test that renders one
            strays.append(relative)
    assert not strays, f"figure writers outside scripts/figures/: {strays}"


@pytest.mark.parametrize("relative", FIXTURES)
def test_the_fixtures_the_harness_loads_resolve(relative):
    """Each declared fixture exists under tests/fixtures and parses as JSON."""
    path = FIXTURES_DIR / relative
    assert path.is_file(), f"missing fixture: tests/fixtures/{relative}"
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        pytest.fail(f"tests/fixtures/{relative} is not parseable JSON: {exc}")


def test_the_fixture_paths_stay_inside_the_fixture_tree():
    """A fixture is a plain relative path: no absolute path, no ``..`` escape."""
    for relative in FIXTURES:
        parts = Path(relative).parts
        assert parts, "empty fixture path"
        assert not Path(relative).is_absolute(), relative
        assert ".." not in parts, relative


def test_every_testref_of_the_manuscript_names_a_collected_test(request):
    r"""Every \testref{...} of main.tex names a test that exists.

    Vacuous while the manuscript carries no testref (it does not yet:
    docs/counts.md counts 0 of both occurrences and distinct ids); real
    from the moment batch 1 cites its tests, when a rephrased or
    renamed anchor fails here instead of silently pointing nowhere.
    """
    cited = [
        argument.replace(r"\_", "_")
        for argument in re.findall(r"\\testref\{([^{}]*)\}", read_manuscript())
    ]
    items = getattr(request.config, "_instrument_items", None)
    assert items is not None, "the collection hook of tests/conftest.py did not run"
    tails = {item.nodeid.rsplit("::", 1)[-1] for item in items}
    bare_names = {tail.split("[", 1)[0] for tail in tails}
    missing = [
        citation
        for citation in cited
        if citation not in tails and citation.split("[", 1)[0] not in bare_names
    ]
    assert not missing, f"main.tex cites tests that do not exist: {missing}"
