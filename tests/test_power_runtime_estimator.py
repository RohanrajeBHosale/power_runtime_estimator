import unittest

from power_runtime_estimator.core import ExperimentPlanInput, estimate_mde_from_fixed_sample, estimate_plan


class PowerRuntimeEstimatorTest(unittest.TestCase):
    def test_estimate_plan(self) -> None:
        request = ExperimentPlanInput(
            baseline_rate=0.12,
            relative_mde=0.1,
            daily_users=20000,
            traffic_allocation=0.5,
        )

        result = estimate_plan(request)

        self.assertGreater(result.required_users_per_variant, 0)
        self.assertGreater(result.estimated_runtime_days, 0)
        self.assertEqual(result.total_required_users, result.required_users_per_variant * 2)

    def test_estimate_mde_from_fixed_sample(self) -> None:
        mde = estimate_mde_from_fixed_sample(baseline_rate=0.1, users_per_variant=10000)
        self.assertGreater(mde, 0)
        self.assertLess(mde, 0.1)


if __name__ == "__main__":
    unittest.main()

