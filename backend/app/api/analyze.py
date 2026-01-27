import json
from pathlib import Path
from fastapi import APIRouter

from app.utils.video_utils import extract_frames
from app.ml.yolo_detector import YOLODetector
from app.ml.risk_scoring import calculate_risk

router = APIRouter()

VIDEO_STORAGE = Path("app/storage/videos")
RESULT_STORAGE = Path("app/storage/results")
FRAME_STORAGE = Path("app/storage/frames")

detector = YOLODetector()

@router.post("/analyze-video/{video_id}")
def analyze_video(video_id: str):
    video_files = list(VIDEO_STORAGE.glob(f"{video_id}.*"))
    if not video_files:
        return {"error": "Video not found"}

    video_path = video_files[0]
    frames_dir = FRAME_STORAGE / video_id

    frame_count = extract_frames(video_path, frames_dir)

    violations = detector.detect_unsafe_objects(frames_dir)
    risk_result = calculate_risk(violations)

    result = {
        "video_id": video_id,
        "frames_extracted": frame_count,
        "violations": violations,
        **risk_result
    }

    result_file = RESULT_STORAGE / f"{video_id}.json"
    with open(result_file, "w") as f:
        json.dump(result, f, indent=2)

    return {
        "message": "Video analyzed successfully",
        "result": result
    }