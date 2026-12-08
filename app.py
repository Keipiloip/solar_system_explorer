
from flask import Flask, jsonify, render_template
import requests
import os
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("SOLAR_SYSTEM_API_KEY")

URL = "https://api.le-systeme-solaire.net/rest/bodies/"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

ISS_API = "https://api.wheretheiss.at/v1"

# Start Flask
app = Flask(__name__)


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Planet details page
@app.route("/planet/<planet_name>")
def planet(planet_name):
    
    response = requests.get(
        f"{URL}{planet_name}", 
        headers=headers,
        timeout=10
    )

    if response.status_code == 404:
        return "planet not found.", 404
    if not response.ok:
        return"planet API returned status {response.status_code}.", 502
    
    planet_data = response.json()

    planet_info = [
    {
        "label": "Masse",
        "value": f"{planet_data['mass']['massValue']:.2f} × 10^{planet_data['mass']['massExponent']} kg",
        "unit": "kg",
    },
    {
        "label": "Volum",
        "value": f"{planet_data['vol']['volValue'] * (10 ** planet_data['vol']['volExponent']):,.0f}".replace(",", " ") + " km³",
    },
    {
        "label": "Diameter",
        "value": f"{planet_data['meanRadius'] * 2:.0f} km",
    },
    {
        "label": "Tetthet",
        "value": f"{planet_data['density']:.2f} g/cm³",
    },
    {
        "label": "Tyngdekraft",
        "value": f"{planet_data['gravity']} m/s²",
    },
    {
        "label": "Årslengde",
        "value": f"{planet_data['sideralOrbit'] / 365.25:.2f} jordår",
    },
    {
        "label": "Døgn i timer",
        "value": f"{planet_data['sideralRotation']:.2f} timer",
    },
    {
        "label": "Snittstemp",
        "value": f"{round(planet_data['avgTemp'] - 273.15)} °C",
    },
]
    return render_template(
        "planet.html", 
        planet_data=planet_data,  
        planet_name=planet_name,
        planet_info=planet_info
)


@app.route("/api/iss")
def iss_data():
    position_response = requests.get(
        f"{ISS_API}/satellites/25544",
        params={"units": "kilometers"},
        timeout=10,
    )
    position = position_response.json()

    coordinates_response = requests.get(
        f"{ISS_API}/coordinates/"
        f"{position['latitude']},{position['longitude']}",
        timeout=10,
    )
    location = coordinates_response.json()

    return jsonify(
        altitude_km=position["altitude"],
        speed_kmh=position["velocity"],
        country_code=location.get("country_code"),
    )



# Start application
if __name__ == "__main__":
    app.run(debug=True)

