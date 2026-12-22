import re
import unittest

from tests.shipped import ROOT, violations

KNOWLEDGE = ROOT / "knowledge" / "asset-generation"
LESSONS = KNOWLEDGE / "lessons"
# an INDEX row: "- `<path under lessons/>` | <applies to>"
INDEX_ROW = re.compile(r"^- `([\w./-]+\.md)` \|", re.M)


class KnowledgeTest(unittest.TestCase):
    def test_base_files_present(self):
        for name in ("README.md", "BEST_PRACTICES.md", "LIBRARY.md", "MODELS.md"):
            self.assertTrue((KNOWLEDGE / name).is_file(), name)

    def test_no_repo_or_owner_specifics(self):
        self.assertEqual(violations(KNOWLEDGE), [])

    def test_no_logs_or_samples(self):
        """Only the base files, and markdown lesson files under lessons/."""
        names = sorted(p.relative_to(KNOWLEDGE).as_posix() for p in KNOWLEDGE.rglob("*") if p.is_file())
        self.assertEqual([n for n in names if not (n.startswith("lessons/") and n.endswith(".md"))],
                         ["BEST_PRACTICES.md", "LIBRARY.md", "MODELS.md", "README.md"])

    def test_index_lists_every_lesson_file(self):
        """lessons/INDEX.md has one row per lesson file and no row for a missing one: an agent finds
        the files on its path from the index alone."""
        self.assertTrue((LESSONS / "INDEX.md").is_file())
        rows = INDEX_ROW.findall((LESSONS / "INDEX.md").read_text(encoding="utf-8"))
        files = sorted(p.relative_to(LESSONS).as_posix() for p in LESSONS.rglob("*.md") if p.name != "INDEX.md")
        self.assertEqual(sorted(rows), files)


class OptionalPackagesTest(unittest.TestCase):
    def test_no_repo_or_owner_specifics(self):
        self.assertEqual(violations(ROOT / "optional"), [])
        self.assertEqual(violations(ROOT / "tests" / "optional"), [])


if __name__ == "__main__":
    unittest.main()
