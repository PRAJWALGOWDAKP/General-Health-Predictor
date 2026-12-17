import pickle
import pandas as pd
from pathlib import Path

# Load the complete trained pipeline
MODEL_PATH = Path(__file__).resolve().parent / "healthmodel1.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"

# Use the same threshold as training
BEST_THRESHOLD = 0.641


def predict_output(user_input: dict):

    df = pd.DataFrame([user_input])

    # Get probability of Risk (class 1)
    risk_probability = float(model.predict_proba(df)[0][1])

    # Apply the same threshold used during training
    if risk_probability >= BEST_THRESHOLD:
        predicted_category = "Risky"
    else:
        predicted_category = "Healthy"

    # Calculate confidence for the predicted class
    confidence = (
        risk_probability
        if predicted_category == "Risky"
        else 1.0 - risk_probability
    )

    return {
        "predicted_category": predicted_category,
        "confidence": round(confidence, 4),
        "class_probabilities": {
            "Healthy": round(1.0 - risk_probability, 4),
            "Risky": round(risk_probability, 4)
        }
    }