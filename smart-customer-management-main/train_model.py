import pandas as pd
import joblib
import os

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

os.makedirs("models", exist_ok=True)

df = pd.read_csv("dataset/customers.csv")

gender_encoder = LabelEncoder()
city_encoder = LabelEncoder()
segment_encoder = LabelEncoder()

df["Gender"] = gender_encoder.fit_transform(df["Gender"])
df["City"] = city_encoder.fit_transform(df["City"])
df["Segment"] = segment_encoder.fit_transform(df["Segment"])

X = df[["Age", "Gender", "Salary", "City"]]
y = df["Segment"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

joblib.dump(model, "models/customer_model.pkl")
joblib.dump(gender_encoder, "models/gender_encoder.pkl")
joblib.dump(city_encoder, "models/city_encoder.pkl")
joblib.dump(segment_encoder, "models/segment_encoder.pkl")

print("Model trained successfully")