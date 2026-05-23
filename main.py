import requests
from twilio.rest import Client

# --- 1. Configuration & API Keys ---
# Replace these with your actual string keys inside the quotes!
# IMPORTANT: Never upload this version to GitHub with your real keys exposed.
api_key = "YOUR_OPENWEATHER_API_KEY_HERE"
account_sid = "YOUR_TWILIO_ACCOUNT_SID_HERE"
auth_token = "YOUR_TWILIO_AUTH_TOKEN_HERE"

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"

# --- 2. Request Parameters ---
weather_params = {
    "lat": 46.947975,  # Latitude for Bern, Switzerland
    "lon": 7.447447,   # Longitude for Bern, Switzerland
    "appid": api_key,
    "cnt": 4,          # Limits the forecast to the next 12 hours
}

# --- 3. Fetching Weather Data ---
response = requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

# --- 4. Analyzing the Data ---
will_rain = False

for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

# --- 5. Sending the SMS Alert ---
if will_rain:
    # Standard local Twilio client connection
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="It's going to rain today. Remember to bring an ☔️",
        from_="YOUR_TWILIO_VIRTUAL_NUMBER",   # e.g., "+1234567890"
        to="YOUR_ACTUAL_CELL_NUMBER"          # e.g., "+0987654321"
    )

    print(f"Success! Message Status: {message.status}")
else:
    print("No rain expected in the next 12 hours. No text sent.")