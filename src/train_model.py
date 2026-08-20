import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from preprocessing import clean_data, create_preprocessor



DATA_PATH = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"

df = pd.read_csv(DATA_PATH)

df = clean_data(df)

print("Dataset loaded and cleaned successfully!")
print("Shape:", df.shape)


DATA_PATH = "../data/..."



X = df.drop(["customerID", "Churn"], axis=1)
y = df["Churn"]

print("X shape:", X.shape)
print("y shape:", y.shape)




X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Train shape:", X_train.shape)
print("Test shape :", X_test.shape)


preprocessor = create_preprocessor(X_train)



model_pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "model",
            LogisticRegression(
                max_iter=1000,
                random_state=42
            )
        )
    ]
)




model_pipeline.fit(
    X_train,
    y_train
)

print("Model trained successfully! ✅")



MODEL_PATH = "models/churn_model.pkl"

joblib.dump(
    model_pipeline,
    MODEL_PATH
)

print("Model saved successfully! ✅")
print("Saved to:", MODEL_PATH)



y_pred = model_pipeline.predict(X_test)

print("Sample predictions:")
print(y_pred[:10])


