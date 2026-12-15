#!/usr/bin/env python3
"""Basic offline validator for the Academic Report Workflow Skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "academic-report-workflow" / "SKILL.md"

REQUIRED_DIRS = [
    ROOT / ".agents" / "skills" / "academic-report-workflow" / "references",
    ROOT / ".agents" / "skills" / "academic-report-workflow" / "templates",
    ROOT / ".agents" / "skills" / "academic-report-workflow" / "checklists",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

def main() -> None:
    if not SKILL.is_file():
        fail(f"Missing required file: {SKILL.relative_to(ROOT)}")

    text = SKILL.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must begin with YAML frontmatter.")

    match = re.match(r"\A---\n(.*?)\n---\n", text, flags=re.S)
    if not match:
        fail("Could not parse YAML frontmatter boundaries.")

    frontmatter = match.group(1)
    if not re.search(r"(?m)^name:\s*academic-report-workflow\s*$", frontmatter):
        fail("Frontmatter name must be academic-report-workflow.")
    if not re.search(r"(?m)^description:\s*\S", frontmatter):
        fail("Frontmatter description is missing.")

    for directory in REQUIRED_DIRS:
        if not directory.is_dir():
            fail(f"Missing required directory: {directory.relative_to(ROOT)}")
        if not any(directory.iterdir()):
            fail(f"Required directory is empty: {directory.relative_to(ROOT)}")

    # Check local reference links used by SKILL.md.
    referenced = re.findall(r"`((?:references|templates|checklists)/[^`]+)`", text)
    skill_dir = SKILL.parent
    missing = [p for p in referenced if not (skill_dir / p).exists()]
    if missing:
        fail("Missing referenced files: " + ", ".join(missing))

    print("PASS: Skill package structure and basic metadata are valid.")
    print("NOTE: This script does not test Antigravity loading or semantic quality.")

if __name__ == "__main__":
    main()
