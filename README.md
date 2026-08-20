# Customer Churn Prediction using Machine Learning

## 🚀 Live Demo

👉 [Customer Churn Prediction App :] (https://customerchurnml-av8hjjhd4rsxsjaiwbkzpq.streamlit.app/)

## 📌 Project Overview

This project predicts whether a telecom customer is likely to churn using Machine Learning.

The project includes data exploration, preprocessing, model training, model evaluation, and a Streamlit web application for real-time customer churn prediction.

---

## 🎯 Objective

The main objective is to identify customers who are likely to leave the company so that businesses can take proactive retention actions.

---

## 📊 Dataset

The project uses the Telco Customer Churn dataset.

The dataset contains customer demographic information, services, contract details, billing information, and churn status.

Target variable:

- `Churn` — `Yes` or `No`

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Jupyter Notebook
- Streamlit
- VS Code

---

## 📁 Project Structure

```text
Customer_churn_ml/
│
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── train_model.py
│   └── predict.py
│
├── models/
│   └── churn_model.pkl
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore