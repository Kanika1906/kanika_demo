def analyze_ingredients(text):
    harmful = ["paraben", "sulfate", "alcohol", "fragrance"]
    good = ["niacinamide", "vitamin c", "hyaluronic acid"]

    score = 100
    warnings = []

    for h in harmful:
        if h in text.lower():
            score -= 20
            warnings.append(f"{h} detected")

    for g in good:
        if g in text.lower():
            score += 10

    score = max(0, min(score, 100))

    return {
        "score": score,
        "verdict": "Safe" if score > 70 else "Moderate" if score > 40 else "Harmful",
        "warnings": warnings
    }