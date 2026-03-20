# Weather Alert App

A Python project that checks the weather forecast using the OpenWeather API and sends a WhatsApp alert through Twilio when rain is expected.

## Overview

This script looks at the next few forecast periods for a chosen location. If it detects rainy weather conditions, it sends a WhatsApp message reminding the user to bring an umbrella.

This project was originally built as a small automation exercise and later cleaned up to use environment variables instead of hardcoded credentials.

## Features

- Fetches weather forecast data from OpenWeather
- Checks upcoming forecast entries for rain
- Sends a WhatsApp alert with Twilio
- Uses environment variables to protect API credentials

## Tech Stack

- Python
- Requests
- Twilio
- python-dotenv
- OpenWeather API

## Project Structure

```text
weather-alert-app/
│── main.py
│── .gitignore
│── requirements.txt
│── README.md
│── .env (not included, used for environment variables).md
```
## How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/weather-alert-app.git
cd weather-alert-app
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a .env file in the project root and add your API credentials:
```text
MY_LAT=your_latitude
MY_LONG=your_longitude
API_KEY=your_openweather_api_key
ACCOUNT_SID=your_twilio_account_sid
AUTH_TOKEN=your_twilio_auth_token
```
4. Run the script:
```text
python main.py
```
## Notes
- The .env file is not included in this repository for security reasons.
- API keys should never be committed to version control.
- If you previously exposed keys, make sure to regenerate them.

## Possible Improvements
- Add support for multiple locations
- Send different alerts based on weather conditions (rain, snow, storms)
- Schedule the script to run automatically (cron job or task scheduler)
- Prevent duplicate alerts within the same day
- Add logging for sent alerts
- Build a simple UI or dashboard

## What I Learned
- How to work with REST APIs in Python
- How to parse and use JSON data
- How to integrate third-party services like Twilio
- How to manage sensitive data using environment variables
- How to refactor and improve an older project for production readiness