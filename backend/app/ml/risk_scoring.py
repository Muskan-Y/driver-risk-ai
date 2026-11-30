import numpy as np
from numpy.linalg import norm
from app.ml.constants import UNSAFE_OBJECTS

SAFE_BASELINE = None


def cosine_distance(a, b):
    return 1 - np.dot(a, b) / (norm(a) * norm(b))


def calculate_behavior_risk(embedding):
    global SAFE_BASELINE

    if SAFE_BASELINE is None:
        SAFE_BASELINE = embedding
        return 0.0

    distance = cosine_distance(embedding, SAFE_BASELINE)
    return min(distance * 5, 10)


def calculate_risk(violations, behavior_embedding=None):
    # YOLO score
    yolo_score = 0
    for obj, count in violations.items():
        yolo_score += UNSAFE_OBJECTS.get(obj, 0) * count

    behavior_score = 0
    behavior_multiplier = 1.0

    if behavior_embedding is not None:
        behavior_score = calculate_behavior_risk(behavior_embedding)
        behavior_multiplier = 1 + (behavior_score / 10)

    final_score = int(yolo_score * behavior_multiplier)
    final_rating = max(100 - final_score * 2, 0)

    if final_rating >= 80:
        risk_level = "Safe"
    elif final_rating >= 50:
        risk_level = "Medium"
    else:
        risk_level = "High"

    return {
        "carelessness_score": final_score,
        "final_rating": final_rating,
        "risk_level": risk_level,
        "behavior_score": round(behavior_score, 2),
        "behavior_multiplier": round(behavior_multiplier, 2),
    }