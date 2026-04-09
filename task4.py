from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

path = os.path.join(os.path.dirname(__file__), "airports.json")

with open(path, "r", encoding="utf-8") as f:
    airports = json.load(f)

@app.route("/airport/<icao>")
def get_airport(icao):
    for a in airports:
        if a["icao"].upper() == icao.upper():
            return jsonify({
                "icao": a["icao"],
                "name": a["name"],
                "city": a["municipality"],
                "country": a["iso_country"]
            })
    return jsonify({"error": "Not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)