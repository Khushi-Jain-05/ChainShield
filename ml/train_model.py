import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

print("Loading dataset...")

data = pd.read_csv("data/network_dataset.csv")

print("Dataset shape:", data.shape)

# Encode categorical columns
label_encoders = {}

for column in data.columns:
    if data[column].dtype == "object":
        le = LabelEncoder()
        data[column] = le.fit_transform(data[column])
        label_encoders[column] = le

# Features (all columns except last)
X = data.iloc[:, :-1]

# Target (last column)
y = data.iloc[:, -1]

print("Training model...")

model = RandomForestClassifier(n_estimators=100)

model.fit(X, y)

joblib.dump(model, "ml/model.pkl")

print("Model saved as ml/model.pkl")
