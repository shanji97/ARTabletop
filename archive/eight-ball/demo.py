"""Explicit loader for the archived billiards sender; listing never opens sockets."""
from __future__ import annotations

import argparse
import ast
from contextlib import contextmanager
import os
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[2]
RUNTIME = ROOT / "PoolSimulatorComponents/CameraAnalysis"
SOURCE = Path(__file__).resolve().parent / "python/testing.py"


@contextmanager
def legacy_context():
    original_directory = Path.cwd()
    original_path = sys.path[:]
    try:
        os.chdir(RUNTIME)
        sys.path.insert(0, str(RUNTIME))
        yield
    finally:
        sys.path[:] = original_path
        os.chdir(original_directory)


def load_demo() -> dict:
    with legacy_context():
        return runpy.run_path(str(SOURCE), run_name="archived_eight_ball_demo")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--list", action="store_true", help="List functions without importing runtime dependencies")
    options.add_argument("--function", help="Explicitly call a legacy function; sender functions connect and loop until interrupted")
    args = parser.parse_args()
    names = [node.name for node in ast.parse(SOURCE.read_text(encoding="utf-8-sig")).body
             if isinstance(node, ast.FunctionDef)]
    if args.function is None:
        print("\n".join(names))
        return
    if args.function not in names:
        parser.error("Unknown archived function: " + args.function)
    with legacy_context():
        namespace = runpy.run_path(str(SOURCE), run_name="archived_eight_ball_demo")
        result = namespace[args.function]()
        if result is not None:
            print(result)


if __name__ == "__main__":
    main()
