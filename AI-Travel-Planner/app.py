import requests
import streamlit as st

api_key ="40o03736bbe0e6faa9b79f5dt4af0a0f"

def get_city_weather(city):
  """Returns current temperature and weather conditions"""
  weather_api_url = f"https://api.shecodes.io/weather/v1/current?query={city}&key={api_key}"
  weather_response = requests.get(weather_api_url)
  weather_response_data = weather_response.json()
  current_temperature = round(weather_response_data['temperature']['current'])
  current_condition = weather_response_data['condition']['description']
  return current_temperature, current_condition

def get_travel_plan(origin, destination, duration):
  """Generates road trip itinerary between 2 cities with AI""" 
  prompt = (f"Provide a road trip itinerary for {duration} days, starting in {origin} and ending in {destination}."
            f"You MUST provide exactly {duration} days, numbered Day 1 through Day {duration}. "
            f"For EACH day provide ONLY: destination, driving time, "
            f"one main activity, and estimated cost in AUD. "
            f"Use ONE short line per day. "
            f"Do not include an introduction or conclusion. "
            f"Use emojis.")
  context = "You are an expert travel agent"
  ai_api_url = f"https://api.shecodes.io/ai/v1/generate?prompt={prompt}&context={context}&key={api_key}"
  travel_response = requests.get(ai_api_url)
  travel_response_data = travel_response.json()
  return travel_response_data['answer']
   

def welcome_message():
  """Displays opening message"""
  st.write("Welcome to the AI Road Trip Planner!")

def credit_message():
  """Displays closing message"""
  st.write("Thank you for using the AI Road Trip Planner! Coded by Elise Duffy")

welcome_message()
origin = st.text_input("Which city does the trip start in?  ").strip().title()
destination = st.text_input('Which city does the trip end?  ').strip().title()
duration = st.number_input("How many days will the trip last?  ",  min_value=1,
    max_value=30,
    value=1,
    step=1)


if st.button("✨ Generate my road trip"):    
    if origin and destination and duration:        
        origin_temperature, origin_condition = get_city_weather(origin)
        destination_temperature, destination_condition = get_city_weather(destination)       
        st.subheader("🌤️ Current Weather")
        st.write (f"The current temperature in {origin} is {origin_temperature}°C with {origin_condition}.")
        st.write (f"The current temperature in {destination} is {destination_temperature}°C with {destination_condition}.")
        with st.spinner("Generating travel itinerary... 🚗"):
            travel_plan = get_travel_plan(origin, destination, duration)
        st.divider()
        st.subheader("🗺️ Your AI Road Trip")
        st.markdown (travel_plan)
        credit_message()
    else:
        st.warning("Please enter starting city, destination and travel length")
