import cv2
from pathlib import Path

def extract_frames(video_path: Path, output_dir: Path, fps: int = 1):
    output_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(video_path))
    video_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(video_fps / fps) if video_fps else 1

    count = 0
    frame_id = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if count % frame_interval == 0:
            frame_file = output_dir / f"frame_{frame_id}.jpg"
            cv2.imwrite(str(frame_file), frame)
            frame_id += 1

        count += 1

    cap.release()
    return frame_id  # number of frames extracted