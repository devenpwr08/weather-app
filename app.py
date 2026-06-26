import requests
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()


API_KEY = ""

API_KEY = os.getenv("WEATHER_API_KEY")


st.set_page_config(
    page_title="weather app"
)

st.title("weather app")
st.write("enter your city name and click the button to get the current weather information")

city = st.text_input("enter the city name")

API_URL =  f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if st.button("fetch weather data"):
    response  = requests.get(API_URL)
    if response.status_code ==200:
        st.success("data fetched successfully")
        data = response.json()
        name =data ["name"]
        country = data["sys"]["country"]
        st.subheader(f"weather data for {name},{country}")
        
        
        #fetch data in variable
        temperature =data ["main"]["temp"]
        humidity =data ["main"]["humidity"]
        pressure = data ["main"]["pressure"]
        windspeed =data ["wind"]["speed"]
        
        col1,col2,col3,col4 = st.columns(4)
        
        col1.metric("🌡️temperature",f"{temperature}°C")
        col2.metric("♨️humidity",f"{humidity}%")
        col3.metric("🗜presssure",f"{pressure}hpa")
        col4.metric("༄windspeed",f"{windspeed}m/s")
        
    else:
        st.error("invalid city name")    
        
    
    
        







     
