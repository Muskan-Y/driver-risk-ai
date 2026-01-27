from app.ml.constants import UNSAFE_OBJECTS

def calculate_risk(violations: dict):
    score = 0

    for obj, count in violations.items():
        weight = UNSAFE_OBJECTS.get(obj, 0)
        score += weight * count

    final_rating = max(100 - score * 2, 0)

    if final_rating >= 80:
        risk = "Safe"
    elif final_rating >= 50:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "carelessness_score": score,
        "final_rating": final_rating,
        "risk_level": risk
    }