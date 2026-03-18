# Import required libraries
import joblib              # For loading trained ML model
import pandas as pd        # For data preprocessing and formatting

# Load pre-trained machine learning model
model = joblib.load("models/model.pkl")


def predict_machine(machine_data):

    # Using the model’s feature names
    columns = model.feature_names_in_

    data = pd.DataFrame([machine_data], columns=columns)

    # Model prediction
    prediction = model.predict(data)[0]

    prob = model.predict_proba(data)[0][1]

    # Risk Categorization
    if prob >= 0.7:
        risk = "High"
    elif prob >= 0.3:
        risk = "Medium"
    else:
        risk = "Low"

    # Health Score Calculation
    health_score = int((1 - prob) * 100)

    return health_score, prob, risk