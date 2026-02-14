from finance_stability_map.report import render_markdown_report
from finance_stability_map.schemas import InstitutionMetrics, StabilityScore


def test_report_contains_expected_sections():
    metrics = InstitutionMetrics("Metro Bank", 12.0, 110.0, 3.0)
    score = StabilityScore("Metro Bank", 63.4, "Moderate")

    report = render_markdown_report(metrics, score)

    assert "# Finance Stability Report: Metro Bank" in report
    assert "## Input Metrics" in report
    assert "## Result" in report
    assert "63.40/100" in report
