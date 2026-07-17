from flask import Flask, render_template, request
import os

from table import extract_rows
    # from preprocess import preprocess_image
from preprocess import preprocess_image
from ocr import extract_row

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():

    image = request.files["image"]

    filepath = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(filepath)

    original,binary = preprocess_image(filepath)

    row_images = extract_rows(original,binary)

    output=[]

    for row in row_images:

        data = extract_row(row)

        if data:

            output.append(
                f"{data['code']}\n"
                f"{data['subject']}\n"
                f"{data['grade']}\n"
            )

    return render_template(
        "index.html",
        text="\n".join(output)
    )

if __name__ == "__main__":
    app.run(debug=True)