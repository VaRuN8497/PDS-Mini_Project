from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    lat = ""
    lon = ""

    if request.method == "POST":
        state = request.form.get("state")
        area = request.form.get("area")
        address = request.form.get("address")

        # Combine address for geocoding
        full_address = f"{address}, {area}, {state}, India"

        # OpenStreetMap Nominatim API
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": full_address,
            "format": "json"
        }

        response = requests.get(url, params=params, headers={
            "User-Agent": "GeoTrace-App"
        })

        data = response.json()

        if data:
            lat = data[0]["lat"]
            lon = data[0]["lon"]

    return render_template("index.html", lat=lat, lon=lon)

if __name__ == "__main__":
    app.run(debug=True)
