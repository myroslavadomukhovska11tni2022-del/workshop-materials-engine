import unittest
from materials_engine import compute_material_with_allowance, estimate_unit_cost

class TestMaterialsEngine(unittest.TestCase):
    def test_allowance(self):
        self.assertEqual(compute_material_with_allowance(2.0, 10.0), 2.2)

    def test_cost(self):
        self.assertEqual(estimate_unit_cost(100.0, 20.0, 0.1)["total_cost"], 132.0)

if __name__ == "__main__":
    unittest.main()
