"""Reporting helpers."""

from .schemas import InstitutionMetrics, StabilityScore


def render_markdown_report(metrics: InstitutionMetrics, score: StabilityScore) -> str:
    """Render a concise markdown summary."""

    return "\n".join(
        [
            f"# Finance Stability Report: {metrics.name}",
            "",
            "## Input Metrics",
            f"- Capital ratio: {metrics.capital_ratio:.2f}%",
            f"- Liquidity ratio: {metrics.liquidity_ratio:.2f}%",
            f"- NPL ratio: {metrics.npl_ratio:.2f}%",
            "",
            "## Result",
            f"- Stability score: **{score.score:.2f}/100**",
            f"- Rating: **{score.rating}**",
        ]
    )
