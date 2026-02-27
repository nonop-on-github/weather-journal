import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = request.form.get("city", "").strip()
    api_key = os.getenv("OPENWEATHER_API_KEY", "")
    error = None
    data = None
    if not city:
        error = "Please enter a city name."
    elif not api_key:
        error = "API key not configured."
    else:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            raw = resp.json()
            data = {
                "city": raw["name"],
                "country": raw["sys"]["country"],
                "temp": round(raw["main"]["temp"]),
                "feels_like": round(raw["main"]["feels_like"]),
                "humidity": raw["main"]["humidity"],
                "description": raw["weather"][0]["description"].capitalize(),
                "icon": raw["weather"][0]["icon"],
            }
        elif resp.status_code == 404:
            error = f"City '{city}' not found."
        else:
            error = "Could not fetch weather. Try again."
    return render_template("result.html", data=data, error=error, city=city)

if __name__ == "__main__":
    app.run(debug=True)
