import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)

from model_performance import evaluate_model_performance, list_symbols_with_ranges


class ModelPerformanceTests(unittest.TestCase):
    def test_reads_project_data_when_started_from_another_directory(self):
        original_directory = os.getcwd()
        with tempfile.TemporaryDirectory() as other_directory:
            try:
                os.chdir(other_directory)
                symbols = list_symbols_with_ranges()
                result = evaluate_model_performance("INFY")
            finally:
                os.chdir(original_directory)

        self.assertIn("IT", symbols)
        self.assertIn("INFY", [entry["symbol"] for entry in symbols["IT"]])
        self.assertNotIn("error", result)
        self.assertGreater(result["evaluation_points"], 0)


if __name__ == "__main__":
    unittest.main()
