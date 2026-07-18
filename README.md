# 🚲 Bike Rental Demand Prediction

A Machine Learning project that predicts bike rental demand using historical rental data, weather conditions, and seasonal information. The application is deployed as an interactive **Streamlit Web Application** for real-time demand prediction.

---

## 📌 Project Overview

This project aims to predict the number of bike rentals using Machine Learning techniques. By analyzing historical rental records along with weather and seasonal information, the model helps bike-sharing companies forecast demand and optimize operations.

---

## 🎯 Business Problem

Bike-sharing companies need accurate demand forecasting to:

- 🚴 Improve bike availability
- 📈 Optimize fleet management
- 💰 Reduce operational costs
- 😊 Enhance customer satisfaction
- 📊 Support data-driven business decisions

---

## 📂 Dataset

The dataset contains historical bike rental records with weather and calendar-related information.

### Features

- Season
- Year
- Month
- Holiday
- Working Day
- Weather Situation
- Temperature
- Humidity
- Wind Speed
- Hour
- Weather Severity
- Comfort Index
- Other engineered features

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib

---

## 🔍 Project Workflow

- Data Collection
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Model Building
- Hyperparameter Tuning
- Model Evaluation
- Model Deployment using Streamlit

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- **XGBoost Regressor** ✅ *(Best Model)*

---

## 📊 Model Performance

| Metric | Value |
|---------|-------|
| Best Model | XGBoost |
| R² Score | **95.29%** |

---

## 🚀 Features

- ✅ Real-time Bike Rental Demand Prediction
- ✅ Interactive Streamlit Dashboard
- ✅ User-Friendly Interface
- ✅ Fast and Accurate Predictions
- ✅ Machine Learning-Powered Forecasting

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/palsamanojkumar-07/bike-rental-prediction.git
```

Move to the project folder:

```bash
cd bike-rental-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## ☁️ Deployment

This application is deployed on **Streamlit Community Cloud**.

🌐 **Live Demo:** https://bike-rental-demand.streamlit.app

---

## 📂 Project Structure

```text
bike-rental-prediction/
│
├── app.py
├── bike_rental_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Future Enhancements

- Improve prediction accuracy using advanced feature engineering
- Deploy using Docker
- Integrate MLflow for experiment tracking
- Build a CI/CD pipeline
- Develop a REST API using FastAPI

---

## 👨‍💻 Developed By

**PALSA MANOJ KUMAR**

📧 Email: palsamanojkumar@gmail.com

🐙 GitHub: https://github.com/palsamanojkumar-07

---
