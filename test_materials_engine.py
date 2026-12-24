import unittest
from materials_engine import (
    CuttingPlan,
    compute_material_with_allowance,
    estimate_unit_cost,
    plan_sheet_cutting,
    summarize_batch_weights,
)


class TestMaterialsEngine(unittest.TestCase):
    def test_compute_material_with_allowance_nominal(self):
        self.assertEqual(compute_material_with_allowance(2.5, 10.0), 2.75)
        self.assertEqual(compute_material_with_allowance(0.0, 20.0), 0.0)

    def test_compute_material_with_allowance_invalid(self):
        with self.assertRaises(ValueError):
            compute_material_with_allowance(-0.1, 10.0)
        with self.assertRaises(ValueError):
            compute_material_with_allowance(1.0, -5.0)

    def test_plan_sheet_cutting_exact_and_ceiling(self):
        plan = plan_sheet_cutting(sheet_area_m2=1.2, part_area_m2=0.3, required_parts=9)
        self.assertEqual(
            plan,
            CuttingPlan(parts_per_sheet=4, sheets_required=3, utilization_ratio=1.0),
        )

    def test_plan_sheet_cutting_errors(self):
        with self.assertRaises(ValueError):
            plan_sheet_cutting(0.5, 0.8, 1)
        with self.assertRaises(ValueError):
            plan_sheet_cutting(1.0, 0.2, 0)

    def test_estimate_unit_cost(self):
        res = estimate_unit_cost(200.0, 50.0, overhead_rate=0.1)
        self.assertEqual(res, {"direct_cost": 250.0, "total_cost": 275.0})

    def test_summarize_batch_weights(self):
        batch = (
            ("PLYWOOD_8MM", 3, 1.4),
            ("STEEL_M6", 20, 0.01),
            ("PLYWOOD_8MM", 2, 1.4),
        )
        self.assertEqual(
            summarize_batch_weights(batch),
            {"PLYWOOD_8MM": 7.0, "STEEL_M6": 0.2},
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
