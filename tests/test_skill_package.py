"""Automated tests for the Academic Report Workflow Skill package and validator."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import validate_package  # noqa: E402


def copy_repo_to_temp(tmp_dir: str) -> Path:
    dest = Path(tmp_dir) / "repo"
    shutil.copytree(
        REPO_ROOT,
        dest,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
    )
    return dest


class SkillPackageTests(unittest.TestCase):
    def test_live_repository_passes_all_checks(self) -> None:
        passed = validate_package.run_all_checks(REPO_ROOT)
        self.assertEqual(len(passed), 10)

    def test_fails_when_frontmatter_name_mismatches(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            skill_md = root / ".agents" / "skills" / "academic-report-workflow" / "SKILL.md"
            text = skill_md.read_text(encoding="utf-8")
            skill_md.write_text(text.replace("name: academic-report-workflow", "name: wrong-name"), encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_frontmatter_and_limits(root)

    def test_fails_when_referenced_file_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            missing_target = root / ".agents" / "skills" / "academic-report-workflow" / "references" / "workflow.md"
            missing_target.unlink()
            with self.assertRaises(AssertionError):
                validate_package.check_references_integrity(root)

    def test_fails_when_orphan_module_exists(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            orphan = root / ".agents" / "skills" / "academic-report-workflow" / "references" / "orphan.md"
            orphan.write_text("# Orphan\n", encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_references_integrity(root)

    def test_fails_when_mode_invariant_removed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            skill_md = root / ".agents" / "skills" / "academic-report-workflow" / "SKILL.md"
            text = skill_md.read_text(encoding="utf-8").replace("`FREEZE`", "`HOLD`")
            skill_md.write_text(text, encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_workflow_consistency(root)

    def test_fails_when_example_mode_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            ex = root / "examples" / "example-prompts.md"
            text = ex.read_text(encoding="utf-8").replace("## 8. FREEZE", "## 8. OTHER")
            ex.write_text(text, encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_examples_coverage(root)

    def test_fails_when_secret_token_injected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            leaked = root / "README.md"
            fake_tok = "gh" + "p_1234567890ABCDEFGHIJKLMNOP"
            leaked.write_text(leaked.read_text(encoding="utf-8") + f"\n{fake_tok}\n", encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_no_secrets(root)

    def test_fails_when_local_path_injected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            leaked = root / "README.md"
            fake_path = "C:\\" + "Users\\alice\\secret"
            leaked.write_text(leaked.read_text(encoding="utf-8") + f"\n{fake_path}\n", encoding="utf-8")
            with self.assertRaises(AssertionError):
                validate_package.check_no_project_contamination(root)

    def test_fails_when_empty_or_duplicate_file_added(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo_to_temp(tmp)
            empty_file = root / "empty.md"
            empty_file.write_bytes(b"")
            with self.assertRaises(AssertionError):
                validate_package.check_hygiene(root)
            empty_file.unlink()

            dup_file = root / "CHANGELOG_COPY.md"
            dup_file.write_bytes((root / "CHANGELOG.md").read_bytes())
            with self.assertRaises(AssertionError):
                validate_package.check_hygiene(root)

    def test_powershell_update_script_syntax(self) -> None:
        ps_exe = shutil.which("pwsh") or shutil.which("powershell")
        if not ps_exe:
            self.skipTest("PowerShell executable not found on PATH.")
        script = REPO_ROOT / "scripts" / "update-global-skill.ps1"
        cmd = (
            "$errors = $null; "
            f"[void][System.Management.Automation.Language.Parser]::ParseFile('{script}', [ref]$null, [ref]$errors); "
            "if ($errors.Count -gt 0) { $errors | ForEach-Object { Write-Error $_.Message }; exit 1 }"
        )
        proc = subprocess.run([ps_exe, "-NoProfile", "-Command", cmd], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)


if __name__ == "__main__":
    unittest.main()
