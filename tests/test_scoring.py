from app.scoring import calculate_risk_score


def test_calculate_risk_score():
    findings = [
        {"severity": "LOW", "issues": []},
        {"severity": "MEDIUM", "issues": ["Unpinned version detected"]},
        {"severity": "HIGH", "issues": ["Missing version"]},
        {"severity": "CRITICAL", "issues": ["Suspicious package name"]},
    ]

    score, level = calculate_risk_score(findings)

    assert isinstance(score, int)
    assert 0 <= score <= 100
    assert level in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


def test_calculate_risk_score_empty():
    score, level = calculate_risk_score([])

    assert score == 0
    assert level == "LOW"