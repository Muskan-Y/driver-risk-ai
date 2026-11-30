import json
from pathlib import Path
from fastapi import APIRouter

router = APIRouter()

RESULT_STORAGE = Path("app/storage/results")
DRIVER_INDEX = Path("app/storage/driver_index.json")

@router.get("/results/{video_id}")
def get_result(video_id: str):
    result_file = RESULT_STORAGE / f"{video_id}.json"
    if not result_file.exists():
        return {"error": "Result not found"}

    with open(result_file) as f:
        return json.load(f)


@router.get("/drivers/ranking")
def driver_ranking():
    if not DRIVER_INDEX.exists():
        return []

    with open(DRIVER_INDEX) as f:
        driver_data = json.load(f)

    ranking = []

    for driver_id, records in driver_data.items():
        avg_score = sum(r["final_rating"] for r in records) / len(records)
        ranking.append({
            "driver_id": driver_id,
            "average_rating": round(avg_score, 2),
            "total_videos": len(records)
        })

    ranking.sort(key=lambda x: x["average_rating"], reverse=True)
    return ranking