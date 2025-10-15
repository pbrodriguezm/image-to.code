import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_html_from_image(image_bytes: bytes) -> str:
    # Convert image to base64
    image_b64 = base64.b64encode(image_bytes).decode("utf-8")

    prompt = (
        "You are an expert front-end developer. "
        "Recreate the provided UI screenshot as pixel-perfect HTML and CSS. "
        "Preserve structure, layout, colors, typography, spacing, and alignment. "
        "Use plain HTML and CSS — no frameworks, no Tailwind, no libraries. "
        "Do not include markdown formatting or explanations. Output only raw HTML code."
    )

    response = client.chat.completions.create(
        model="gpt-4o",  # Supports vision and text
        temperature=0.15,
        messages=[
            {"role": "system", "content": "You generate accurate HTML+CSS from screenshots."},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_b64}"}}
                ],
            },
        ],
    )

    html = response.choices[0].message.content.strip()
    html = html.replace("```html", "").replace("```", "").strip()
    return html

def enhance_with_mui(html_input: str) -> str:
    """
    Rewrites an HTML document replacing native form elements
    (inputs, buttons, selects) with Material UI React components.
    Keeps structure, layout and styling consistent.
    """
    prompt = (
        "You are an expert React and Material UI engineer. "
        "Take the following HTML code and convert it into JSX using Material UI components. "
        "Replace <input> with <TextField>, <button> with <Button>, <select> with <Select>, "
        "and ensure proper props (label, variant='outlined', fullWidth where needed). "
        "Preserve all layout containers (<div>, flex, spacing) and inline styles. "
        "Do NOT include explanations or markdown fences — output ONLY the final JSX code."
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.15,
        messages=[
            {"role": "system", "content": "You generate precise React JSX using Material UI."},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "text", "text": html_input}
                ],
            },
        ],
    )

    jsx = response.choices[0].message.content.strip()
    jsx = jsx.replace("```jsx", "").replace("```", "").strip()
    return jsx
