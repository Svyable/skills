"""Regression tests for structural validation (stdlib only)."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_skills import validate_repository, validate_skill, ROOT


class SkillValidationTests(unittest.TestCase):
    def test_repository(self):
        self.assertEqual(validate_repository(ROOT), [])

    def test_missing_canonical(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(validate_repository(Path(tmp)))

    def test_invalid_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "SKILL.md"
            path.write_text("# No frontmatter\n", encoding="utf-8")
            self.assertTrue(validate_skill(path))

    def test_wrong_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "example"
            folder.mkdir()
            path = folder / "SKILL.md"
            path.write_text("---\nname: other\ndescription: Test skill\n---\nInstructions.\n",
                            encoding="utf-8")
            self.assertTrue(validate_skill(path))

    def test_missing_ship_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "sven"
            folder.mkdir()
            path = folder / "SKILL.md"
            canonical = (ROOT / "skills" / "sven" / "SKILL.md").read_text(encoding="utf-8")
            path.write_text(canonical.replace("## 5. Ship", "## 5. Stop"), encoding="utf-8")
            self.assertTrue(any("stage headings" in e for e in validate_skill(path)))


if __name__ == "__main__":
    unittest.main()
