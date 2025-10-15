import cv2
import numpy as np
from PIL import Image
import io
import torch
from transformers import Owlv2Processor, Owlv2ForObjectDetection

# Carga del modelo de detección visual
model_id = "google/owlv2-base-patch16"
processor = Owlv2Processor.from_pretrained(model_id)
model = Owlv2ForObjectDetection.from_pretrained(model_id)

def extract_layout(image_bytes):
    """
    Detect visual elements and return structured layout data with bounding boxes.
    """
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Convert to tensor and run inference
    inputs = processor(text=["button", "input", "text", "image", "icon"], images=image, return_tensors="pt")
    outputs = model(**inputs)

    target_sizes = torch.Tensor([image.size[::-1]])
    results = processor.post_process_object_detection(outputs=outputs, target_sizes=target_sizes)[0]

    layout = []
    for score, label, box in zip(results["scores"], results["labels"], results["boxes"]):
        if score < 0.3:
            continue
        layout.append({
            "type": processor.tokenizer.convert_ids_to_tokens(label.item()),
            "score": float(score),
            "box": [float(x) for x in box.tolist()]
        })

    return layout
