from transformers import AutoFeatureExtractor, AutoModelForVideoClassification
import torch
from PIL import Image

class VJEPA2Encoder:
    def __init__(self, device="cpu"):
        # Use the huggingface model
        self.device = device
        self.model_name = "facebook/v-jepa-2"
        self.model = AutoModelForVideoClassification.from_pretrained(self.model_name).to(device)
        self.feature_extractor = AutoFeatureExtractor.from_pretrained(self.model_name)

    def detect_actions(self, frame_path):
        """
        Input: path to a frame (image)
        Output: list of actions predicted by V-JEPA2
        """
        img = Image.open(frame_path).convert("RGB")

        # Preprocess the frame
        inputs = self.feature_extractor(images=img, return_tensors="pt")
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        # Forward pass
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probs = torch.softmax(logits, dim=-1)
            top_idx = torch.topk(probs, k=3).indices[0].tolist()  # top 3 actions

        # Map indices to action labels
        labels = [self.model.config.id2label[idx] for idx in top_idx]

        return labels