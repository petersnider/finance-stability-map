"""Core schemas used by the finance stability map prototype."""

from dataclasses import dataclass


@dataclass(frozen=True)
class InstitutionMetrics:
    """Input indicators for a financial institution."""

    name: str
    capital_ratio: float
    liquidity_ratio: float
    npl_ratio: float


@dataclass(frozen=True)
class StabilityScore:
    """Computed normalized score and associated qualitative rating."""

    institution: str
    score: float
    rating: str
