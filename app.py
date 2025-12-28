from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained ML model
model = joblib.load("pm25_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    try:
        features = np.array([[ 
            float(data["temperature"]),
            float(data["humidity"]),
            float(data["wind_speed"]),
            float(data["pressure"]),
            float(data["cloud_cover"]),
            float(data["latitude"]),
            float(data["longitude"])
        ]])

        prediction = model.predict(features)[0]

        return jsonify({
            "predicted_pm25": round(float(prediction), 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
