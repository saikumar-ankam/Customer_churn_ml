import pandas as pd
import joblib


MODEL_PATH = "models/churn_model.pkl"

model = joblib.load(MODEL_PATH)

print("Model loaded successfully! ✅")


def predict_customer(customer_data):
    """
    Predict customer churn from customer data.
    """

    customer_df = pd.DataFrame([customer_data])

    prediction = model.predict(customer_df)

    return prediction[0]


customer_data = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 10,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 80.0,
    "TotalCharges": 800.0
}


result = predict_customer(customer_data)

print("Churn Prediction:", result)