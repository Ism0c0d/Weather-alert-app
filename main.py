import requests
from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()
MY_LAT = os.getenv("MY_LAT")
MY_LONG = os.getenv("MY_LONG")
API_KEY = os.getenv("API_KEY")
ACCOUNT_SID = os.getenv("ACCOUNT_SID")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")
parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": API_KEY,
    "units": "metric",
    "cnt": 4
}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast",params=parameters).json()
response.raise_for_status()
client = Client(ACCOUNT_SID, AUTH_TOKEN)
for forcast in response["list"]:
    if forcast["weather"][0]["id"]<700:
        message = client.messages.create(
            from_="whatsapp:+14155238886",
            body= "Bring an umbrella today☔",
            to="whatsapp:+12014911990"
        )
        break
