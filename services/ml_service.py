import joblib

model = joblib.load("models/customer_model.pkl")

gender_encoder = joblib.load(
    "models/gender_encoder.pkl"
)

city_encoder = joblib.load(
    "models/city_encoder.pkl"
)

segment_encoder = joblib.load(
    "models/segment_encoder.pkl"
)


def predict_segment(age, gender, salary, city):

    gender = gender_encoder.transform(
        [gender]
    )[0]

    city = city_encoder.transform(
        [city]
    )[0]

    prediction = model.predict(
        [[age, gender, salary, city]]
    )

    return segment_encoder.inverse_transform(
        prediction
    )[0]