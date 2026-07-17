
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("bike_rental_model.pkl")

st.title("Bike Rental Demand Prediction")

# Inputs
hr = st.slider("Hour", 0, 23, 12)

weekday = st.selectbox(
    "Weekday",
    [0,1,2,3,4,5,6])

temp = st.slider("Temperature", 0.0, 1.0, 0.5)
atemp = st.slider("Feeling Temperature", 0.0, 1.0, 0.5)
hum = st.slider("Humidity", 0.0, 1.0, 0.5)
windspeed = st.slider("Wind Speed", 0.0, 1.0, 0.2)

year = st.selectbox("Year", [2011, 2012])

month = st.slider("Month", 1, 12, 6)
day = st.slider("Day", 1, 31, 15)

# Derived Features
peak_hour = 1 if hr in [7,8,9,17,18,19] else 0
is_weekend = 1 if weekday in [0,6] else 0
temp_diff = atemp - temp
working_hour = 1 if 9 <= hr <= 18 else 0
comfort_index = (temp + atemp) / 2

# One-Hot Features
season_springer = 0
season_summer = 1
season_winter = 0

yr_2012 = 1 if year == 2012 else 0

mnth_2 = 1 if month == 2 else 0
mnth_3 = 1 if month == 3 else 0
mnth_4 = 1 if month == 4 else 0
mnth_5 = 1 if month == 5 else 0
mnth_6 = 1 if month == 6 else 0
mnth_7 = 1 if month == 7 else 0
mnth_8 = 1 if month == 8 else 0
mnth_9 = 1 if month == 9 else 0
mnth_10 = 1 if month == 10 else 0
mnth_11 = 1 if month == 11 else 0
mnth_12 = 1 if month == 12 else 0

holiday_Yes = 0

weather_severity = 1

if st.button("Predict Demand"):

    input_data = pd.DataFrame([{
        'hr': hr,
        'weekday': weekday,
        'temp': temp,
        'atemp': atemp,
        'hum': hum,
        'windspeed': windspeed,
        'year': year,
        'month': month,
        'day': day,
        'peak_hour': peak_hour,
        'is_weekend': is_weekend,
        'temp_diff': temp_diff,
        'season_springer': season_springer,
        'season_summer': season_summer,
        'season_winter': season_winter,
        'yr_2012': yr_2012,
        'mnth_10': mnth_10,
        'mnth_11': mnth_11,
        'mnth_12': mnth_12,
        'mnth_2': mnth_2,
        'mnth_3': mnth_3,
        'mnth_4': mnth_4,
        'mnth_5': mnth_5,
        'mnth_6': mnth_6,
        'mnth_7': mnth_7,
        'mnth_8': mnth_8,
        'mnth_9': mnth_9,
        'holiday_Yes': holiday_Yes,
        'workingday_Working Day': 1,
        'weathersit_Heavy Rain': 0,
        'weathersit_Light Snow': 0,
        'weathersit_Mist': 0,
        'weather_severity': weather_severity,
        'working_hour': working_hour,
        'comfort_index': comfort_index
    }])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Bike Rental Count: {int(prediction[0])}"
    )
