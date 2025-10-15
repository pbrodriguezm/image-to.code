import cv2, pytesseract, numpy as np, io
from PIL import Image

def analyze_image(image_bytes):
    img = np.array(Image.open(io.BytesIO(image_bytes)).convert("RGB"))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    data = pytesseract.image_to_data(gray, output_type=pytesseract.Output.DICT)
    texts = []
    for i, t in enumerate(data["text"]):
        if int(data["conf"][i]) > 60 and t.strip():
            texts.append({"text": t, "pos": [int(data["left"][i]), int(data["top"][i]), int(data["width"][i]), int(data["height"][i])]})
    pixels = img.reshape(-1, 3)
    cols, cnt = np.unique(pixels, axis=0, return_counts=True)
    dom = [f"rgb({c[0]},{c[1]},{c[2]})" for c in cols[cnt.argsort()[-3:][::-1]]]
    return {"texts": texts, "dominant_colors": dom}
