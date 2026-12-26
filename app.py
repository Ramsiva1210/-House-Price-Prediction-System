import streamlit as st
import pandas as pd
import joblib

model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction System")
st.write("Enter house details to estimate its price.")

medinc = st.number_input("Median Income", value=5.0)
age = st.number_input("House Age", value=20)
rooms = st.number_input("Average Rooms", value=6.0)
bedrooms = st.number_input("Average Bedrooms", value=1.0)
population = st.number_input("Population", value=1000)
occupancy = st.number_input("Average Occupancy", value=3.0)
latitude = st.number_input("Latitude", value=34.05)
longitude = st.number_input("Longitude", value=-118.25)

if st.button("Predict House Price"):

    house = pd.DataFrame([{
        "MedInc": medinc,
        "HouseAge": age,
        "AveRooms": rooms,
        "AveBedrms": bedrooms,
        "Population": population,
        "AveOccup": occupancy,
        "Latitude": latitude,
        "Longitude": longitude
    }])

    price = model.predict(house)[0] * 100000

    st.success("Estimated House Price: $" + format(price, ",.2f"))