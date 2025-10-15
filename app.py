import os
from datetime import datetime
from flask import Flask, request, render_template
from dotenv import load_dotenv
from core.openai_generator import generate_html_from_image
from PIL import UnidentifiedImageError
from core.openai_generator import generate_html_from_image, enhance_with_mui

# Cargar variables de entorno (OPENAI_API_KEY)
load_dotenv()

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    try:
        if "image" not in request.files:
            return "No se envió ninguna imagen", 400

        image_bytes = request.files["image"].read()
        print("📸 Enviando imagen a GPT-4o para reconstrucción visual exacta...")
        final_html = generate_html_from_image(image_bytes)

        # Guardar HTML base
        os.makedirs("outputs", exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        html_path = os.path.join("outputs", f"generated_{timestamp}.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(final_html)
        print(f"✅ HTML generado en {html_path}")

        # Reemplazo IA → Material UI
        print("🎨 Generando versión con Material UI...")
        mui_code = enhance_with_mui(final_html)
        mui_path = os.path.join("outputs", f"generated_{timestamp}_mui.jsx")
        with open(mui_path, "w", encoding="utf-8") as f:
            f.write(mui_code)
        print(f"✅ JSX con MUI guardado en {mui_path}")

        return render_template("result.html", html_output=final_html)

    except UnidentifiedImageError:
        return "Error: el archivo no parece ser una imagen válida.", 400
    except Exception as e:
        print(f"❌ Error al procesar la imagen: {e}")
        return str(e), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
