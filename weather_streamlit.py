import streamlit as st
import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

def get_weather(city_name, measurement):
    if measurement == "imperial":
        units = {"temp": "°F", "wind": "mph", "api_param": "imperial"}
    else:
        units = {"temp": "°C", "wind": "m/s", "api_param": "metric"}
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units={measurement}"
    response = requests.get(url)

    return response, units

def main():
    st.title("Weather App")

    city_name = st.text_input("Choose a city:")
    measurement_mode = st.text_input("Choose measurement:")

    if st.button("Find out weather"):
        response, units = get_weather(city_name, measurement_mode)

        if response.status_code == 200:
            data = response.json()

            col1, col2, col3 = st.columns(3)
            col1.metric("Temperature", f"{data['main']['temp']} {units['temp']}")
            col2.metric("Wind", f"{data['wind']['speed']} {units['wind']}")
            col3.metric("Humidity", f"{data['main']['humidity']} %")

            st.write(f"Description: {data['weather'][0]['description']}")
        
        elif response.status_code == 400:
            st.error("City not found.")
        else:
            st.error("Connection error.")

if __name__ == "__main__":
    main()