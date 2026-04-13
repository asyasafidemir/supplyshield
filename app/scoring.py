def calculate_risk_score(findings):
    score = 0

    for f in findings:
        if f["severity"] == "LOW":
            score += 5
        elif f["severity"] == "MEDIUM":
            score += 15
        elif f["severity"] == "HIGH":
            score += 25
        elif f["severity"] == "CRITICAL":
            score += 40

    # maksimum skor = dependency sayısı * 40
    max_score = len(findings) * 40

    if max_score == 0:
        return 0, "LOW"

    normalized = int((score / max_score) * 100)

    # genel risk seviyesi
    if normalized < 20:
        level = "LOW"
    elif normalized < 50:
        level = "MEDIUM"
    elif normalized < 80:
        level = "HIGH"
    else:
        level = "CRITICAL"

    return normalized, level