from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# TODO: change this to your real Azure API URL
API_URL = "https://proud-rock-095301e1e.3.azurestaticapps.net"

@app.route("/")
def index():
    return render_template("index.html", prediction=None)

@app.route("/predict", methods=["POST"])
def predict():
    # Grab values from the form
    age = int(request.form["age"])
    gender = int(request.form["gender"])
    country = int(request.form["country"])
    highest_deg = int(request.form["highest_deg"])
    code_experience = int(request.form["code_experience"])
    current_title = int(request.form["current_title"])
    company_size = int(request.form["company_size"])

    # Build JSON payload matching EXPECTED_COLS in your API
    payload = {
        "age": age,
        "gender": gender,
        "country": country,
        "highest_deg": highest_deg,
        "code_experience": code_experience,
        "current_title": current_title,
        "company_size": company_size
    }

    # Call your Azure API
    resp = requests.post(API_URL, json=payload)
    data = resp.json()
    prediction = data.get("prediction", "Error")

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)