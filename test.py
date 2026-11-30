import os
from io import BytesIO

from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/")
def create_meme():
    uploaded_file = request.files.get("image")
    top_text = request.form.get("top_text", "").strip()
    bottom_text = request.form.get("bottom_text", "").strip()

    if not uploaded_file or not uploaded_file.filename:
        return "Izberi sliko.", 400

    try:
        with Image.open(uploaded_file.stream) as original:
            meme = ImageOps.exif_transpose(original).convert("RGB")
    except (UnidentifiedImageError, OSError):
        return "Datoteke ni mogoče odpreti kot sliko.", 400

    width, height = meme.size
    margin = max(1, height // 20)
    font = ImageFont.load_default(size=max(1, min(width, height) // 10))
    draw = ImageDraw.Draw(meme)

    draw.text(
        (width // 2, margin),
        top_text,
        font=font,
        anchor="mt",
        fill="white",
        stroke_width=2,
        stroke_fill="black",
    )
    draw.text(
        (width // 2, height - margin),
        bottom_text,
        font=font,
        anchor="mb",
        fill="white",
        stroke_width=2,
        stroke_fill="black",
    )

    output = BytesIO()
    meme.save(output, format="PNG")
    output.seek(0)
    return send_file(output, mimetype="image/png")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)