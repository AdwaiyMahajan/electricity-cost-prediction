import joblib
import pickle
import pandas as pd
from src.data_preprocessing import preprocess_data

# load model
model = joblib.load("models/model.pkl")

# load scaler + columns
with open("models/scaler.pkl", "rb") as f:
    scaler, columns = pickle.load(f)

def predict(input_data: dict):
    df = pd.DataFrame([input_data])

    X = preprocess_data(
        df,
        training=False,
        scaler=scaler,
        columns=columns
    )

    prediction = model.predict(X)

    return float(prediction[0])