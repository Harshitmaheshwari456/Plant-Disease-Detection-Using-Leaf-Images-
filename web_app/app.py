import os
import sys
from flask import Flask, render_template, request, jsonify

sys.path.insert(0, os.path.dirname(__file__))
from utils.model_utils import load_model, predict, demo_predict

app = Flask(__name__, template_folder=".", static_folder=".", static_url_path="")

# don't allow files bigger than 16 MB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp", "bmp"}

# load the model when the server starts
MODEL_DIR = os.path.join(os.path.dirname(__file__), "model")
model, class_names, device, is_demo = load_model(MODEL_DIR)

if is_demo:
    print("WARNING: model not found, running in demo mode")
else:
    print(f"Model loaded - {len(class_names)} classes on {device}")


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html", demo_mode=is_demo, num_classes=len(class_names))


@app.route("/predict", methods=["POST"])
def predict_route():
    # check if image was uploaded
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Please select a leaf image."}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Please upload a JPG, PNG, or WEBP image."}), 400

    image_bytes = file.read()

    if len(image_bytes) == 0:
        return jsonify({"error": "The uploaded file is empty."}), 400

    try:
        if is_demo:
            result = demo_predict(image_bytes, class_names)
        else:
            result = predict(image_bytes, model, class_names, device)
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=True, port=5000)
