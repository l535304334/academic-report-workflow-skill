#!/usr/bin/env python3
"""Offline validator for the Academic Report Workflow Skill package."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import sys

MODES = ("PLAN", "RESEARCH", "DRAFT", "REVIEW", "REVISE", "FORMAT", "AUDIT", "FREEZE")
REQUIRED_SUBDIRS = ("references", "templates", "checklists")
EXPECTED_TEMPLATES = (
    "PROJECT_CONTEXT.md",
    "REQUIREMENTS.md",
    "LITERATURE_LEDGER.md",
    "DECISIONS.md",
    "REVIEW_REPORT.md",
    "FINAL_ACCEPTANCE.md",
)

# Encoded patterns avoid embedding literal test-trigger tokens in source code.
PROJECT_CONTAMINATION_PATTERNS = [
    ("Windows user path", re.compile(r"[A-Za-z]:\\" + r"Users\\", re.IGNORECASE)),
    ("Windows Desktop path", re.compile(r"\\" + r"Desktop\\", re.IGNORECASE)),
    ("Specific course project", re.compile("\u667a\u80fd\u5e94\u7528\u5b9e\u8bad")),
    ("Question bank project", re.compile("\u9898\u5e93\u5546\u4e1a\u5316")),
    ("Travel course project", re.compile("\u6c5f\u5357\u51fa\u884c")),
    ("Hardcoded student ID prefix", re.compile("\u5b66\u53f7" + r"\s*[:\uff1a]\s*\d{6,}")),
]

SECRET_PATTERNS = [
    ("GitHub classic PAT", re.compile(r"gh" + r"p_[A-Za-z0-9]{20,}")),
    ("GitHub OAuth token", re.compile(r"gh" + r"o_[A-Za-z0-9]{20,}")),
    ("GitHub fine-grained PAT", re.compile(r"github" + r"_pat_[A-Za-z0-9_]{20,}")),
    ("Google API key", re.compile(r"AI" + r"za[0-9A-Za-z_-]{20,}")),
    ("OpenAI-style secret key", re.compile(r"\bsk" + r"-[A-Za-z0-9]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAK" + r"IA[0-9A-Z]{16}\b")),
    ("Private key header", re.compile(r"-----BEGIN [A-Z ]*PRIVATE " + r"KEY-----")),
    ("Email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
]

DISALLOWED_MODEL_VENDORS = re.compile(
    r"\b(gpt-4|gpt-5|claude|opus|sonnet|haiku|gemini|openai|anthropic)\b",
    re.IGNORECASE,
)

STRAY_FILE_NAMES = {".ds_store", "thumbs.db"}
STRAY_SUFFIXES = (".tmp", ".bak", ".swp", ".log")


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        rel_parts = path.relative_to(root).parts
        if ".git" in rel_parts or "__pycache__" in rel_parts:
            continue
        if path.is_file():
            files.append(path)
    return files


def parse_frontmatter(skill_text: str) -> tuple[dict[str, str], str]:
    normalized = skill_text.replace("\r\n", "\n")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", normalized, flags=re.S)
    if not match:
        raise ValueError("SKILL.md must begin with valid YAML frontmatter delimited by '---'.")

    fm_raw, body = match.group(1), match.group(2)
    fields: dict[str, str] = {}
    current_key: str | None = None
    for line in fm_raw.splitlines():
        if not line.strip():
            continue
        if re.match(r"^[A-Za-z0-9_-]+:\s*", line):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", "|", ">", "|-"):
                fields[key] = ""
                current_key = key
            else:
                fields[key] = val.strip("\"'")
                current_key = key
        elif current_key and line.startswith((" ", "\t")):
            sep = " " if fields[current_key] else ""
            fields[current_key] = f"{fields[current_key]}{sep}{line.strip()}"
        else:
            raise ValueError(f"Unsupported YAML frontmatter line: {line!r}")
    return fields, body


def check_structure(root: Path) -> None:
    skills_parent = root / ".agents" / "skills"
    skill_dir = skills_parent / "academic-report-workflow"
    skill_md = skill_dir / "SKILL.md"
    if not skills_parent.is_dir():
        raise AssertionError("Missing .agents/skills directory.")
    if not skill_md.is_file():
        raise AssertionError(f"Missing required file: {skill_md.relative_to(root)}")
    for sub in REQUIRED_SUBDIRS:
        subdir = skill_dir / sub
        if not subdir.is_dir():
            raise AssertionError(f"Missing required directory: {subdir.relative_to(root)}")
        if not any(subdir.iterdir()):
            raise AssertionError(f"Required directory is empty: {subdir.relative_to(root)}")


def check_frontmatter_and_limits(root: Path) -> None:
    skill_md = root / ".agents" / "skills" / "academic-report-workflow" / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)

    name = fields.get("name", "")
    if name != "academic-report-workflow":
        raise AssertionError(f"Frontmatter name must be 'academic-report-workflow', got {name!r}.")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9-]+", name):
        raise AssertionError("Frontmatter name violates lowercase-hyphenated / 64-char limit.")

    desc = fields.get("description", "")
    if not desc:
        raise AssertionError("Frontmatter description is missing.")
    if len(desc) > 1024:
        raise AssertionError(f"Frontmatter description exceeds 1024 chars ({len(desc)}).")
    if not re.search(r"(do not|don't)\s+(invoke|use|trigger)", desc, re.IGNORECASE):
        raise AssertionError("Frontmatter description should include explicit negative triggers.")

    if fields.get("disable-slash-command", "false").lower() == "true":
        raise AssertionError("disable-slash-command must not be true.")

    body_lines = body.splitlines()
    body_bytes = len(body.encode("utf-8"))
    if len(body_lines) > 500:
        raise AssertionError(f"SKILL.md body exceeds 500 lines ({len(body_lines)}).")
    if body_bytes > 24000:
        raise AssertionError(f"SKILL.md body exceeds 24,000 bytes ({body_bytes}).")


def check_references_integrity(root: Path) -> None:
    skill_dir = root / ".agents" / "skills" / "academic-report-workflow"
    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")

    # 1) Every path referenced in SKILL.md must exist.
    skill_refs = set(re.findall(r"(?:references|templates|checklists)/[A-Za-z0-9_.-]+\.md", skill_text))
    if not skill_refs:
        raise AssertionError("SKILL.md does not reference any local modules.")
    for rel in sorted(skill_refs):
        if not (skill_dir / rel).is_file():
            raise AssertionError(f"Broken reference in SKILL.md: {rel}")

    # 2) Every file in references/, templates/, checklists/ must be linked by SKILL.md.
    for sub in REQUIRED_SUBDIRS:
        for f in sorted((skill_dir / sub).glob("*.md")):
            rel = f"{sub}/{f.name}"
            if rel not in skill_refs:
                raise AssertionError(f"Orphan skill module not referenced in SKILL.md: {rel}")

    # 3) Check Markdown links inside all .md files under skill_dir and root docs.
    md_files = list(skill_dir.rglob("*.md")) + [
        p
        for p in (
            root / "README.md",
            root / "README.en.md",
            root / "CONTRIBUTING.md",
            root / "CHANGELOG.md",
        )
        if p.is_file()
    ]
    for md in md_files:
        content = md.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]+)?\)", content):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                raise AssertionError(f"Broken relative link '{target}' in {md.relative_to(root)}")

    readme_zh = (root / "README.md").read_text(encoding="utf-8")
    readme_en_path = root / "README.en.md"
    if not readme_en_path.is_file():
        raise AssertionError("Missing English README: README.en.md")
    readme_en = readme_en_path.read_text(encoding="utf-8")
    if "(README.en.md)" not in readme_zh:
        raise AssertionError("README.md must link to README.en.md for language switching.")
    if "(README.md)" not in readme_en:
        raise AssertionError("README.en.md must link back to README.md for language switching.")


def check_markdown_encoding(root: Path) -> None:
    for path in iter_repo_files(root):
        if path.suffix.lower() != ".md":
            continue
        raw = path.read_bytes()
        if not raw.strip():
            raise AssertionError(f"Empty Markdown file: {path.relative_to(root)}")
        if raw.startswith(b"\xef\xbb\xbf"):
            raise AssertionError(f"UTF-8 BOM not allowed in {path.relative_to(root)}")
        if b"\x00" in raw:
            raise AssertionError(f"NUL byte found in {path.relative_to(root)}")
        try:
            raw.decode("utf-8", errors="strict")
        except UnicodeDecodeError as exc:
            raise AssertionError(f"Invalid UTF-8 in {path.relative_to(root)}: {exc}") from exc


def check_templates_completeness(root: Path) -> None:
    templates_dir = root / ".agents" / "skills" / "academic-report-workflow" / "templates"
    for tpl_name in EXPECTED_TEMPLATES:
        tpl_path = templates_dir / tpl_name
        if not tpl_path.is_file():
            raise AssertionError(f"Missing required template: {tpl_name}")
        content = tpl_path.read_text(encoding="utf-8")
        if "|---" not in content:
            raise AssertionError(f"Template {tpl_name} is missing structured Markdown table.")

    final_acc = (templates_dir / "FINAL_ACCEPTANCE.md").read_text(encoding="utf-8")
    for status in ("PASS", "FAIL", "PARTIAL", "NOT CHECKED", "NOT APPLICABLE"):
        if status not in final_acc:
            raise AssertionError(f"FINAL_ACCEPTANCE.md missing status token: {status}")

    review_tpl = (templates_dir / "REVIEW_REPORT.md").read_text(encoding="utf-8")
    for sev in ("P0", "P1", "P2", "P3"):
        if sev not in review_tpl:
            raise AssertionError(f"REVIEW_REPORT.md missing severity token: {sev}")

    ledger_tpl = (templates_dir / "LITERATURE_LEDGER.md").read_text(encoding="utf-8")
    for level in ("L1", "L2", "L3"):
        if level not in ledger_tpl:
            raise AssertionError(f"LITERATURE_LEDGER.md missing level token: {level}")


def check_workflow_consistency(root: Path) -> None:
    skill_dir = root / ".agents" / "skills" / "academic-report-workflow"
    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    readme_text = (root / "README.md").read_text(encoding="utf-8")
    readme_en_text = (root / "README.en.md").read_text(encoding="utf-8")

    for mode in MODES:
        if f"`{mode}`" not in skill_text:
            raise AssertionError(f"SKILL.md is missing mode `{mode}`.")
        if mode not in readme_text:
            raise AssertionError(f"README.md is missing mode {mode}.")
        if mode not in readme_en_text:
            raise AssertionError(f"README.en.md is missing mode {mode}.")

    invariants = [
        ("REVIEW read-only", r"REVIEW.*read-only"),
        ("REVISE preserve approved", r"REVISE.*preserv"),
        ("FORMAT preserve technical", r"FORMAT.*never alter technical design"),
        ("AUDIT NOT CHECKED", r"Never mark a `NOT CHECKED` item as `PASS`"),
        ("FREEZE preserve history", r"never delete historical versions"),
    ]
    for label, pattern in invariants:
        if not re.search(pattern, skill_text, re.IGNORECASE):
            raise AssertionError(f"SKILL.md missing required mode invariant: {label}")

    # Generic skill files must not hardcode specific AI model vendors.
    for md in skill_dir.rglob("*.md"):
        content = md.read_text(encoding="utf-8")
        hit = DISALLOWED_MODEL_VENDORS.search(content)
        if hit:
            raise AssertionError(
                f"Generic skill file {md.relative_to(root)} must not reference model vendor '{hit.group(0)}'."
            )


def check_examples_coverage(root: Path) -> None:
    examples_file = root / "examples" / "example-prompts.md"
    if not examples_file.is_file():
        raise AssertionError("Missing examples/example-prompts.md.")
    content = examples_file.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^##\s+", content)[1:]
    if len(sections) < len(MODES):
        raise AssertionError(f"Expected at least {len(MODES)} mode examples, found {len(sections)}.")

    for mode in MODES:
        matched = [s for s in sections if re.search(rf"\b{mode}\b", s.splitlines()[0])]
        if not matched:
            raise AssertionError(f"examples/example-prompts.md missing section for mode {mode}.")
        block = matched[0]
        if "/academic-report-workflow" not in block:
            raise AssertionError(f"Example for {mode} must invoke /academic-report-workflow.")
        if mode in ("REVIEW", "AUDIT") and not re.search(
            r"do not (edit|modify)|read-only", block, re.IGNORECASE
        ):
            raise AssertionError(f"Example for read-only mode {mode} must forbid file modifications.")


def check_no_project_contamination(root: Path) -> None:
    for path in iter_repo_files(root):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in PROJECT_CONTAMINATION_PATTERNS:
            if pattern.search(text):
                raise AssertionError(
                    f"Project-specific contamination ({label}) detected in {path.relative_to(root)}."
                )


def check_no_secrets(root: Path) -> None:
    for path in iter_repo_files(root):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in SECRET_PATTERNS:
            match = pattern.search(text)
            if match:
                raise AssertionError(
                    f"Potential secret/PII ({label}) detected in {path.relative_to(root)}."
                )


def check_hygiene(root: Path) -> None:
    hashes: dict[str, Path] = {}
    for path in root.rglob("*"):
        rel_parts = path.relative_to(root).parts
        if ".git" in rel_parts or "__pycache__" in rel_parts:
            continue
        if not path.is_file():
            continue
        if path.name.lower() in STRAY_FILE_NAMES or path.suffix.lower() in STRAY_SUFFIXES:
            raise AssertionError(f"Stray temporary/OS file found: {path.relative_to(root)}")
        raw = path.read_bytes()
        if len(raw) == 0:
            raise AssertionError(f"Empty (0-byte) file found: {path.relative_to(root)}")
        digest = hashlib.sha256(raw).hexdigest()
        if digest in hashes:
            raise AssertionError(
                f"Duplicate file content: {path.relative_to(root)} == {hashes[digest].relative_to(root)}"
            )
        hashes[digest] = path


def check_global_parity(root: Path, global_dir: Path) -> None:
    if not global_dir.is_dir():
        raise AssertionError(f"Global skill directory does not exist: {global_dir}")
    ws_skill = root / ".agents" / "skills" / "academic-report-workflow"
    ws_map = {
        p.relative_to(ws_skill).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(ws_skill.rglob("*"))
        if p.is_file()
    }
    gl_map = {
        p.relative_to(global_dir).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(global_dir.rglob("*"))
        if p.is_file()
    }
    if ws_map != gl_map:
        missing = sorted(set(ws_map) - set(gl_map))
        extra = sorted(set(gl_map) - set(ws_map))
        diff = sorted(k for k in (set(ws_map) & set(gl_map)) if ws_map[k] != gl_map[k])
        raise AssertionError(
            f"Global install parity mismatch (missing={missing}, extra={extra}, diff={diff})"
        )


def run_all_checks(root: Path, compare_global: Path | None = None) -> list[str]:
    checks = [
        ("1. Skill directory structure", lambda: check_structure(root)),
        ("2. YAML frontmatter & Antigravity limits", lambda: check_frontmatter_and_limits(root)),
        ("3. File reference integrity", lambda: check_references_integrity(root)),
        ("4. Markdown UTF-8 encoding", lambda: check_markdown_encoding(root)),
        ("5. Template completeness", lambda: check_templates_completeness(root)),
        ("6. Workflow consistency & invariants", lambda: check_workflow_consistency(root)),
        ("7. Example prompt mode coverage", lambda: check_examples_coverage(root)),
        ("8. Project-specific leak scan", lambda: check_no_project_contamination(root)),
        ("9. Privacy & secrets scan", lambda: check_no_secrets(root)),
        ("10. File hygiene (empty/duplicate/temp)", lambda: check_hygiene(root)),
    ]
    if compare_global is not None:
        checks.append(("11. Global install SHA-256 parity", lambda: check_global_parity(root, compare_global)))

    passed: list[str] = []
    for label, fn in checks:
        fn()
        passed.append(label)
    return passed


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Academic Report Workflow Skill package.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root directory to validate.",
    )
    parser.add_argument(
        "--compare-global",
        type=Path,
        default=None,
        help="Optional global skill directory path to verify SHA-256 parity.",
    )
    args = parser.parse_args()

    try:
        passed = run_all_checks(args.root.resolve(), args.compare_global.resolve() if args.compare_global else None)
    except AssertionError as exc:
        print(f"FAIL: {exc}")
        return 1
    except ValueError as exc:
        print(f"FAIL: {exc}")
        return 1

    for label in passed:
        print(f"PASS: {label}")
    print(f"PASS: All {len(passed)} validation checks succeeded.")
    print("NOTE: Offline validation does not replace Antigravity UI loading or interactive invocation checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
