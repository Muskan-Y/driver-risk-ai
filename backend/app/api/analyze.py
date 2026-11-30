import json
from pathlib import Path
from fastapi import APIRouter
from app.utils.video_utils import extract_frames
from app.ml.yolo_detector import YOLODetector
from app.ml.risk_scoring import calculate_risk
from app.ml.action_ranges import merge_action_segments
from app.ml.vjepa2_encoder import VJEPA2Encoder

# Paths
DRIVER_INDEX = Path("app/storage/driver_index.json")
VIDEO_STORAGE = Path("app/storage/videos")
RESULT_STORAGE = Path("app/storage/results")
FRAME_STORAGE = Path("app/storage/frames")

router = APIRouter()
detector = YOLODetector()

@router.post("/analyze-video/{video_id}")
def analyze_video(video_id: str):
    video_files = list(VIDEO_STORAGE.glob(f"{video_id}.*"))
    if not video_files:
        return {"error": "Video not found"}

    video_path = video_files[0]
    frames_dir = FRAME_STORAGE / video_id

    # Step 1: Extract frames from video
    frame_count = extract_frames(video_path, frames_dir)

    # Step 2: Detect unsafe objects using YOLO
    violations = detector.detect_unsafe_objects(frames_dir)

    # Step 3: Detect driver actions using V-JEPA2
    timeline = []
    vjepa_encoder = VJEPA2Encoder(device="cpu")  # use "cuda" if GPU available

    for frame_file in sorted(frames_dir.glob("*.jpg")):
        # Predict actions for this frame
        actions = vjepa_encoder.detect_actions(frame_file)

        # Assume filename is like "0.jpg", "1.jpg" => convert to seconds
        segment = {
            "time_sec": int(frame_file.stem),
            "actions": actions,
            "risk": 0  # will be updated if needed
        }
        timeline.append(segment)

    # Step 4: Merge continuous action segments
    action_ranges = merge_action_segments(timeline)

    # Step 5: Calculate risk score from violations
    risk_result = calculate_risk(violations)

    # Step 6: Prepare final result JSON
    result = {
        "video_id": video_id,
        "frames_extracted": frame_count,
        "violations": violations,
        "carelessness_score": risk_result["carelessness_score"],
        "final_rating": risk_result["final_rating"],
        "risk_level": risk_result["risk_level"],
        "action_timeline": action_ranges  # include actions with timestamps
    }

    # Step 7: Save result
    RESULT_STORAGE.mkdir(parents=True, exist_ok=True)
    result_file = RESULT_STORAGE / f"{video_id}.json"
    with open(result_file, "w") as f:
        json.dump(result, f, indent=2)
    
    return {
        "message": "Video analyzed successfully",
        "result": result
    }