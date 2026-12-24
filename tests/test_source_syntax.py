"""Parse the primary lab scripts without importing dependencies or reading datasets."""
import ast
import pathlib
import tokenize
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
LAB = ROOT / "02-experiment-tracking"

class SourceSyntaxTests(unittest.TestCase):
    def test_primary_lab_scripts_parse(self):
        for name in ("preprocess_data.py", "train.py", "hpo.py", "register_model.py"):
            with self.subTest(script=name):
                path = LAB / name
                self.assertTrue(path.is_file(), name)
                with tokenize.open(path) as source:
                    ast.parse(source.read(), filename=str(path))

if __name__ == "__main__":
    unittest.main()
