import joblib
import pandas as pd

print("Loading IDS model...")

import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model = joblib.load(os.path.join(BASE_DIR, "ml", "model.pkl"))

def detect_attack(feature_row):

    df = pd.DataFrame([feature_row])

    prediction = model.predict(df)

    return prediction[0]
