from flask import Flask, request, jsonify
from flask_cors import CORS
from database import save_prediction,create_table
from predict import predict_email
import joblib
import os

app = Flask(__name__)
CORS(app)

create_table()  # Ensure the database table is created when the app starts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

# Load trained model and vectorizer
if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
else:
    model = None
    vectorizer = None


@app.route("/")
def home():
    return jsonify({
        "message": "AI Email Spam Detection API is Running"
    })


@app.route("/predict", methods=["POST"])
def predict():

    
    data = request.get_json()

    subject = data.get("subject", "")
    message = data.get("message", "")

    result = predict_email(subject, message)

    return jsonify(result)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
    