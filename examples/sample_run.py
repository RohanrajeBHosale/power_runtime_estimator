from pprint import pprint

from power_runtime_estimator.core import ExperimentPlanInput, estimate_mde_from_fixed_sample, estimate_plan


request = ExperimentPlanInput(
    baseline_rate=0.08,
    relative_mde=0.12,
    daily_users=50000,
    traffic_allocation=0.6,
)

result = estimate_plan(request)
pprint(result)
print("MDE with 20k users/variant:", estimate_mde_from_fixed_sample(0.08, 20000))

