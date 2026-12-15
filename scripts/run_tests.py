#!/usr/bin/env python3
"""Unified test entry for the Academic Report Workflow Skill repository."""
from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    print("==> Running package validator...")
    val_proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_package.py"), "--root", str(ROOT)],
        cwd=ROOT,
    )
    if val_proc.returncode != 0:
        return val_proc.returncode

    print("\n==> Running unittest suite...")
    test_proc = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT,
    )
    return test_proc.returncode


if __name__ == "__main__":
    sys.exit(main())
