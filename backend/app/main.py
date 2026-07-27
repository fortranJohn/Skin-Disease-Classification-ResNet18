from flask import Flask, request, jsonify
from flask_cors import CORS
import torch

from model import load_model
from utils import prepare_image
from config import (
    DEVICE,
    MODEL_PATH,
    ALLOWED_EXTENSIONS,
    MAX_FILE_SIZE
)

app = Flask(__name__)
CORS(app)
model = load_model(MODEL_PATH)


# ROUTES


@app.route("/")
def home():
    return "Server is running"

@app.route("/predict", methods = ["POST"])
def predict():
    try:
        # Check if  the file is in the request
        if "file" not in request.files:
            return jsonify({"error": "No file part in the request"}), 400
        
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected for uploading"}), 400
        
        # print(request.files)

        # Preprocess the image
        image = prepare_image(file)
        image = image.to(DEVICE)

        # Inference
        with torch.no_grad():
            output = model(image)

            probalities = torch.softmax(output, dim=1)
            confidence, prediction = torch.max(probalities, dim=1)

            # Map Label
            predicted_class = label_map[prediction.item()]
            confidence_score = round(confidence.item() * 100, 2)

            return jsonify({
                "prediction": predicted_class,
                "confidence": confidence_score
            })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

label_map = {
    0: "akiec",
    1: "bcc",
    2: "bkl",
    3: "df",
    4: "nv",
    5: "mel",
    6: "vasc"
}


# RUN SERVER (MUST BE LAST)


if __name__ == "__main__":
    app.run(debug=True)