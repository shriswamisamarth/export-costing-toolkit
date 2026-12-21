import sys, unittest
sys.path.insert(0, "src")
from export_costing import bags_needed, cbam_flag, landed_cost

class CostingTest(unittest.TestCase):
    def test_bags_exact(self):
        self.assertEqual(bags_needed(20, 25), 800)

    def test_bags_partial_rounds_up(self):
        self.assertEqual(bags_needed(20.01, 25), 801)

    def test_landed_cost_breakdown(self):
        r = landed_cost(100, 800, freight_total=16000,
                        insurance_total=800, duty_percent=5)
        self.assertEqual(r["goods_total"], 80000)
        self.assertEqual(r["duty_total"], 4840)
        self.assertEqual(r["per_unit_landed"], round(101640 / 800, 4))

    def test_cbam_flag(self):
        self.assertIsNotNone(cbam_flag(True, "7318.15", False))
        self.assertIsNone(cbam_flag(True, "7318.15", True))
        self.assertIsNone(cbam_flag(False, "7318.15", False))
        self.assertIsNone(cbam_flag(True, "1006.30", False))

if __name__ == "__main__":
    unittest.main()
