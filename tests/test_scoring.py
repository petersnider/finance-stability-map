from finance_stability_map.scoring import compute_stability_score
from finance_stability_map.schemas import InstitutionMetrics


def test_compute_stability_score_strong_case():
    metrics = InstitutionMetrics("Safe Bank", 18.0, 180.0, 1.0)
    result = compute_stability_score(metrics)

    assert result.score > 75
    assert result.rating == "Strong"


def test_compute_stability_score_weak_case():
    metrics = InstitutionMetrics("Risky Bank", 8.0, 80.0, 12.0)
    result = compute_stability_score(metrics)

    assert result.score == 0
    assert result.rating == "Weak"
