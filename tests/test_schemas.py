from finance_stability_map.schemas import InstitutionMetrics, StabilityScore


def test_schema_objects_store_values():
    metrics = InstitutionMetrics("Bank A", 14.0, 125.0, 2.5)
    score = StabilityScore("Bank A", 82.3, "Strong")

    assert metrics.name == "Bank A"
    assert metrics.capital_ratio == 14.0
    assert score.rating == "Strong"
