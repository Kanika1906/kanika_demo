def analyze_ingredients(text, skin_type):
    text = text.lower()

    harmful = ["paraben", "sulfate", "alcohol", "fragrance"]
    caution = ["silicone", "peg", "phenoxyethanol"]
    good = ["niacinamide", "hyaluronic acid", "ceramide", "vitamin c"]

    ingredients = [i.strip() for i in text.split(",")]

    safe, warn, bad = [], [], []

    for ing in ingredients:
        if not ing:
            continue

        if any(h in ing for h in harmful):
            bad.append(ing)
        elif any(c in ing for c in caution):
            warn.append(ing)
        elif any(g in ing for g in good):
            safe.append(ing)
        else:
            warn.append(ing)

    score = 100 - (len(bad)*25 + len(warn)*10)
    score = max(0, min(score, 100))

    rec = []

    if skin_type == "dry":
        rec.append("Use hydrating ingredients like hyaluronic acid")
    if skin_type == "oily":
        rec.append("Avoid heavy oils and pore-clogging ingredients")
    if len(bad) > 0:
        rec.append("Avoid products with harmful ingredients")

    return {
        "score": score,
        "safe": safe,
        "caution": warn,
        "harmful": bad,
        "total": len(safe) + len(warn) + len(bad),
        "recommendations": rec
    }