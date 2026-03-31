from __future__ import annotations

from dataclasses import dataclass
from math import ceil, sqrt
from statistics import NormalDist


@dataclass(frozen=True)
class ExperimentPlanInput:
    baseline_rate: float
    relative_mde: float
    daily_users: int
    traffic_allocation: float = 1.0
    variants: int = 2
    alpha: float = 0.05
    power: float = 0.8


@dataclass(frozen=True)
class PowerAnalysisResult:
    required_users_per_variant: int
    total_required_users: int
    estimated_runtime_days: int
    absolute_mde: float


def estimate_plan(request: ExperimentPlanInput) -> PowerAnalysisResult:
    absolute_mde = request.baseline_rate * request.relative_mde
    z_alpha = NormalDist().inv_cdf(1 - request.alpha / 2)
    z_beta = NormalDist().inv_cdf(request.power)

    pooled_variance = (2 * request.baseline_rate * (1 - request.baseline_rate))
    required_per_variant = ceil(((z_alpha + z_beta) ** 2 * pooled_variance) / (absolute_mde**2))

    daily_users_in_test = max(int(request.daily_users * request.traffic_allocation), request.variants)
    daily_users_per_variant = max(daily_users_in_test // request.variants, 1)
    runtime_days = ceil(required_per_variant / daily_users_per_variant)

    return PowerAnalysisResult(
        required_users_per_variant=required_per_variant,
        total_required_users=required_per_variant * request.variants,
        estimated_runtime_days=runtime_days,
        absolute_mde=round(absolute_mde, 4),
    )


def estimate_mde_from_fixed_sample(
    baseline_rate: float,
    users_per_variant: int,
    alpha: float = 0.05,
    power: float = 0.8,
) -> float:
    if users_per_variant <= 0:
        raise ValueError("users_per_variant must be positive")

    z_alpha = NormalDist().inv_cdf(1 - alpha / 2)
    z_beta = NormalDist().inv_cdf(power)
    pooled_variance = 2 * baseline_rate * (1 - baseline_rate)
    absolute_mde = sqrt(((z_alpha + z_beta) ** 2 * pooled_variance) / users_per_variant)
    return round(absolute_mde, 4)

