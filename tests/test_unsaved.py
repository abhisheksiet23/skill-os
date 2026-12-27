import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skillmesh/skills/project-manage/scripts/unsaved.py"


class SharedRepositoryTests(unittest.TestCase):
    def test_project_folder_counts_only_its_own_work(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def git(*args):
                subprocess.run(["git", "-C", temp, "-c", "user.name=t", "-c", "user.email=t@example.com",
                                "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)

            git("init", "-q")
            for name in ("one", "two"):
                (root / name).mkdir()
                (root / name / "file.txt").write_text("a", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "start")
            (root / "two" / "file.txt").write_text("b", encoding="utf-8")
            (root / "two" / "new.txt").write_text("c", encoding="utf-8")

            def report(folder):
                return subprocess.run([sys.executable, str(SCRIPT), str(folder)], capture_output=True, text=True, check=True).stdout

            self.assertIn("nothing uncommitted", report(root / "one"))
            self.assertIn("1 changed and 1 new files", report(root / "two"))
            self.assertIn("1 changed and 1 new files", report(root))


if __name__ == "__main__":
    unittest.main()
