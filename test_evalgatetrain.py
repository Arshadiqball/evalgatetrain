import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import evalgatetrain

class EvalGateTrainTests(unittest.TestCase):
    def test_lower_score_is_dropped(self):
        result = evalgatetrain.consider(0.8, 0.7, "step-2")
        self.assertFalse(result["keep"])

    def test_equal_score_is_kept(self):
        self.assertTrue(evalgatetrain.consider(0.8, 0.8, "step-2")["keep"])

    def test_higher_score_is_kept(self):
        self.assertTrue(evalgatetrain.consider(0.2, 0.9, "step-3")["keep"])

    def test_score_above_one_rejected(self):
        with self.assertRaises(ValueError):
            evalgatetrain.consider(0.2, 1.4, "step-3")

if __name__ == "__main__":
    unittest.main()
