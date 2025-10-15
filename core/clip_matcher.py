from transformers import CLIPProcessor, CLIPModel
from PIL import Image
import torch, io
print("⬇️ Cargando CLIP (ViT-B/32)...")
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
proc = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
dev = "mps" if torch.backends.mps.is_available() else "cpu"
model.to(dev)
print(f"✅ CLIP en {dev.upper()}")

def classify_components(img_bytes):
    image = Image.open(io.BytesIO(img_bytes))
    labels = ["button", "input field", "label", "icon", "navbar", "tab"]
    inp = proc(text=labels, images=image, return_tensors="pt", padding=True)
    inp = {k: v.to(dev) for k, v in inp.items()}
    out = model(**inp)
    probs = out.logits_per_image.softmax(dim=1).detach().cpu().numpy()[0]
    return [{"type": labels[probs.argmax()], "confidence": float(probs.max())}]
