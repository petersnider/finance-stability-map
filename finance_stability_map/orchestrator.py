"""Orchestration entrypoint tying scoring, reporting, and narrative generation."""

from .agents import NarrativeAgent
from .report import render_markdown_report
from .scoring import compute_stability_score
from .schemas import InstitutionMetrics


def run_analysis(metrics: InstitutionMetrics) -> dict[str, str | float]:
    score = compute_stability_score(metrics)
    report = render_markdown_report(metrics, score)
    summary = NarrativeAgent().create_summary(report)
    return {
        "institution": score.institution,
        "score": score.score,
        "rating": score.rating,
        "report": report,
        "summary": summary,
    }
