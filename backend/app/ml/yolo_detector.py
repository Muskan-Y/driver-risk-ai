from ultralytics import YOLO
from pathlib import Path
from collections import defaultdict

from app.ml.constants import UNSAFE_OBJECTS

class YOLODetector:
    def __init__(self, model_name: str = "yolov8n.pt"):
        self.model = YOLO(model_name)

    def detect_unsafe_objects(self, frames_dir: Path):
        violations = defaultdict(int)

        for frame in frames_dir.glob("*.jpg"):
            results = self.model(str(frame), verbose=False)

            for r in results:
                for cls_id in r.boxes.cls.tolist():
                    label = self.model.names[int(cls_id)]
                    if label in UNSAFE_OBJECTS:
                        violations[label] += 1

        return dict(violations)