from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# Tillåtna namn
ALLOWED_NAMES = ["Tina", "TINA", "tina"]

# Hämta Function URL från miljövariabel
FUNCTION_URL = os.getenv("FUNCTION_URL")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/validate-name", methods=["POST"])
def validate_name():
    data = request.json
    name = data.get("name")

    if name not in ALLOWED_NAMES:
        return jsonify({"valid": False, "message": "Det var inte det förväntade namnet, försök igen."})

    return jsonify({"valid": True})

@app.route("/log-choice", methods=["POST"])
def log_choice():
    data = request.json
    choice = data.get("choice")
    name = data.get("name")

    if FUNCTION_URL:
        requests.post(FUNCTION_URL, json={"name": name, "choice": choice})

    return jsonify({"status": "logged"})

if __name__ == "__main__":
    app.run(debug=True)


