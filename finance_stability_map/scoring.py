"""Scoring logic for the finance stability map."""

from .schemas import InstitutionMetrics, StabilityScore


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def compute_stability_score(metrics: InstitutionMetrics) -> StabilityScore:
    """Compute a weighted 0-100 stability score.

    Heuristic normalization:
    - capital_ratio: 8% poor, 20% excellent
    - liquidity_ratio: 80% poor, 200% excellent
    - npl_ratio: 12% poor, 0% excellent (lower is better)
    """

    capital_norm = _clamp((metrics.capital_ratio - 8.0) / 12.0, 0.0, 1.0)
    liquidity_norm = _clamp((metrics.liquidity_ratio - 80.0) / 120.0, 0.0, 1.0)
    npl_norm = _clamp((12.0 - metrics.npl_ratio) / 12.0, 0.0, 1.0)

    score = (capital_norm * 0.4 + liquidity_norm * 0.35 + npl_norm * 0.25) * 100.0

    if score >= 75:
        rating = "Strong"
    elif score >= 50:
        rating = "Moderate"
    else:
        rating = "Weak"

    return StabilityScore(
        institution=metrics.name,
        score=round(score, 2),
        rating=rating,
    )
