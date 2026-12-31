import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)

from advanced_risk_analysis import AdvancedRiskAnalyzer


class AdvancedRiskAnalysisTests(unittest.TestCase):
    def test_analysis_finds_project_data_when_started_from_another_directory(self):
        original_directory = os.getcwd()
        with tempfile.TemporaryDirectory() as other_directory:
            try:
                os.chdir(other_directory)
                result = AdvancedRiskAnalyzer().analyze_sector_risk("IT")
            finally:
                os.chdir(original_directory)

        self.assertNotIn("error", result)
        self.assertGreater(result["total_stocks"], 0)


if __name__ == "__main__":
    unittest.main()
