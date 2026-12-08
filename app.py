
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template
import requests

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("SOLAR_SYSTEM_API_KEY")

PLANET_API_URL = "https://api.le-systeme-solaire.net/rest/bodies/"

API_HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Where the ISS API is hosted.
ISS_API = "https://api.wheretheiss.at/v1"

SCALE_NAMES = {
    3: "thousand",
    6: "million",
    9: "billion",
    12: "trillion",
    15: "quadrillion",
    18: "quintillion",
    21: "sextillion",
    24: "septillion",
    27: "octillion",
}

# Start the Flask application.
app = Flask(__name__)


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Planet details page
@app.route("/planet/<planet_name>")
def planet(planet_name):
    response = requests.get(
        f"{PLANET_API_URL}{planet_name}",
        headers=API_HEADERS,
        timeout=10,
    )

    # Handle errors from the planet API.
    if response.status_code == 404:
        return "planet not found.", 404
    if not response.ok:
        return "planet API returned status {response.status_code}.", 502

    planet_data = response.json()

    # The API stores mass and volume as a value multiplied by a power of ten.
    mass = planet_data["mass"]
    exponent = mass["massExponent"]
    # Use powers of 1,000 so the result matches names such as million and billion.
    scale = exponent // 3 * 3
    scale_name = SCALE_NAMES.get(scale)

    # Convert the scientific notation to a readable short-scale value when possible.
    if scale_name:
        amount = mass["massValue"] * (10 ** (exponent - scale))
        formatted_amount = f"{amount:.2f}".rstrip("0").rstrip(".")
        mass_display = f"{formatted_amount} {scale_name} kg"
    else:
        mass_display = f"{mass['massValue']:.2f} × 10^{exponent} kg"

    # Format volume using the same scale names as mass.
    volume = planet_data["vol"]
    volume_exponent = volume["volExponent"]
    volume_scale = volume_exponent // 3 * 3
    volume_scale_name = SCALE_NAMES.get(volume_scale)

    if volume_scale_name:
        volume_amount = volume["volValue"] * (10 ** (volume_exponent - volume_scale))
        formatted_volume = f"{volume_amount:.2f}".rstrip("0").rstrip(".")
        volume_display = f"{formatted_volume} {volume_scale_name} km³"
    else:
        volume_amount = volume["volValue"] * (10 ** volume_exponent)
        volume_display = f"{volume_amount:,.0f}".replace(",", " ") + " km³"

    # Pass the finished labels and values to the template for display.
    planet_info = [
        {
            "label": "Mass",
            "value": mass_display,
            "unit": "kg",
        },
        {
            "label": "Volume",
            "value": volume_display,
        },
        {
            "label": "Diameter",
            "value": f"{planet_data['meanRadius'] * 2:.0f} km",
        },
        {
            "label": "Density",
            "value": f"{planet_data['density']:.2f} g/cm³",
        },
        {
            "label": "Gravity",
            "value": f"{planet_data['gravity']} m/s²",
        },
        {
            "label": "Orbital Period",
            "value": f"{planet_data['sideralOrbit'] / 365.25:.2f} Earth years",
        },
        {
            "label": "Sidereal Rotation",
            "value": f"{planet_data['sideralRotation']:.2f} hours",
        },
        {
            "label": "Average Temperature",
            "value": f"{round(planet_data['avgTemp'] - 273.15)} °C",
        },
    ]
    return render_template(
        "planet.html",
        planet_data=planet_data,
        planet_name=planet_name,
        planet_info=planet_info,
    )


# ISS data panel.
@app.route("/api/iss")
def iss_data():
    # The country lookup needs coordinates from the position response, so these
    # two requests must run one after the other.
    position_response = requests.get(
        f"{ISS_API}/satellites/25544",
        params={"units": "kilometers"},
        timeout=10,
    )
    position = position_response.json()

    # Convert the ISS coordinates into a country code (or an unknown/ocean value).
    coordinates_response = requests.get(
        f"{ISS_API}/coordinates/"
        f"{position['latitude']},{position['longitude']}",
        timeout=10,
    )
    location = coordinates_response.json()

    # Return the ISS data as JSON.
    return jsonify(
        altitude_km=position["altitude"],
        speed_kmh=position["velocity"],
        country_code=location.get("country_code"),
    )

# Run the Flask application.
if __name__ == "__main__":
    app.run(debug=True)

