#!/usr/bin/env python3
"""
Entry point for figure generation

This module coordinates the execution of all figure generators.
It can be run individually or as part of the build pipeline.

Freshness: the committed figures are deterministic, so regenerating them
costs minutes to reproduce bytes that are already in the tree.  A stamp
(`.freshness.json`) records the digest of everything that can change the
render — these sources, the Python dependency set, and the figures
themselves — and a run whose stamp still matches is skipped.  Any edit on
either side invalidates it, and `--force` bypasses it outright.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Optional

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from generators import (
    generate,
    generate_all,
    list_figures,
)

FIGURES_DIR = Path(__file__).resolve().parent
STAMP_PATH = FIGURES_DIR / ".freshness.json"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _digest(entries) -> str:
    """One digest over sorted (name, sha256) pairs."""
    h = hashlib.sha256()
    for name, digest in sorted(entries):
        h.update(f"{name}\n{digest}\n".encode())
    return h.hexdigest()


def _sources_digest(project_root: Path) -> str:
    files = sorted(FIGURES_DIR.rglob("*.py"))
    files += [
        p for p in (project_root / "pyproject.toml", project_root / "uv.lock")
        if p.exists()
    ]
    return _digest(
        (str(p.relative_to(project_root)), _sha(p)) for p in files
    )


def _outputs_digest(output_dir: Path) -> str:
    files = sorted(p for p in output_dir.iterdir() if p.is_file())
    return _digest((p.name, _sha(p)) for p in files)


def _stamp_matches(project_root: Path, output_dir: Path) -> bool:
    """True when the recorded stamp still describes this working tree."""
    if not STAMP_PATH.exists() or not output_dir.is_dir():
        return False
    try:
        stamp = json.loads(STAMP_PATH.read_text())
    except (OSError, ValueError):
        return False
    return stamp == {
        "algorithm": "sha256",
        "sources": _sources_digest(project_root),
        "outputs": _outputs_digest(output_dir),
    }


def _write_stamp(project_root: Path, output_dir: Path) -> None:
    STAMP_PATH.write_text(
        json.dumps(
            {
                "algorithm": "sha256",
                "sources": _sources_digest(project_root),
                "outputs": _outputs_digest(output_dir),
            },
            indent=2,
        )
        + "\n"
    )


def main(args: Optional[list[str]] = None) -> int:
    """
    Main function that executes figure generators.

    Args:
        args: Command line arguments (optional, for testing)

    Returns:
        Exit code (0 = success, >0 = error)
    """
    parser = argparse.ArgumentParser(
        description="Generate figures for the Ω_PCF paper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate all figures (skipped when the stamp still matches)
  python main.py

  # Regenerate regardless of the stamp
  python main.py --force

  # Report freshness without generating anything
  python main.py --check

  # List available figures
  python main.py --list
        """
    )

    parser.add_argument(
        "--figure",
        "-f",
        type=str,
        help="Generate only a specific figure (by name)"
    )

    parser.add_argument(
        "--list",
        "-l",
        action="store_true",
        help="List all available figures"
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help="Regenerate even when the freshness stamp matches"
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help="Report whether the committed figures are fresh, without generating"
    )

    parser.add_argument(
        "--output-dir",
        "-o",
        type=str,
        default="images",
        help="Output directory for figures (default: images)"
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Verbose mode (show more information)"
    )

    parsed_args = parser.parse_args(args)

    # Resolve absolute path for output directory
    project_root = Path(__file__).parent.parent.parent
    output_dir = project_root / parsed_args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    if parsed_args.list:
        print("Available figures:")
        for name in list_figures():
            print(f"  - {name}")
        return 0

    if parsed_args.check:
        fresh = _stamp_matches(project_root, output_dir)
        print(
            "✓ figures are fresh (stamp matches sources and outputs)"
            if fresh
            else "✗ figures are stale (stamp missing or mismatched)"
        )
        return 0 if fresh else 1

    # A targeted run is explicit: it always executes, and re-stamps.
    skip = (
        not parsed_args.figure
        and not parsed_args.force
        and _stamp_matches(project_root, output_dir)
    )
    if skip:
        print(
            "✓ Figures are up to date; skipping regeneration "
            "(use --force to regenerate)."
        )
        return 0

    try:
        if parsed_args.figure:
            # Generate a specific figure
            if parsed_args.verbose:
                print(f"Generating figure: {parsed_args.figure}")
            generate(parsed_args.figure, output_dir, verbose=parsed_args.verbose)
        else:
            # Generate all figures
            if parsed_args.verbose:
                print(f"Generating all figures in: {output_dir}")
            generate_all(output_dir, verbose=parsed_args.verbose)

        _write_stamp(project_root, output_dir)

        if parsed_args.verbose:
            print(f"\n✓ Figures generated successfully in: {output_dir}")

        return 0

    except Exception as e:
        print(f"❌ Error generating figures: {e}", file=sys.stderr)
        if parsed_args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
