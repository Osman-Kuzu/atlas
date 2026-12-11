import os
import tempfile
import unittest

import atlas


class AtlasTest(unittest.TestCase):
    def test_counts_and_skips_git(self):
        with tempfile.TemporaryDirectory() as d:
            os.mkdir(os.path.join(d, ".git"))
            with open(os.path.join(d, ".git", "HEAD"), "w", encoding="utf-8") as f:
                f.write("ref: refs/heads/main\n")
            with open(os.path.join(d, "a.py"), "w", encoding="utf-8") as f:
                f.write("x = 1\n")
            rows = dict(atlas.map_tree(d))
        self.assertEqual(rows, {"a.py": 1})

    def test_render_marks_binary(self):
        text = atlas.render([("a.py", 1), ("pic.png", None)])
        self.assertIn("atlas: 2 files", text)
        self.assertIn("pic.png  (binary)", text)


if __name__ == "__main__":
    unittest.main()
