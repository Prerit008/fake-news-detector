from flask import Flask, render_template, request
import joblib
import sys
import os
import certifi

os.environ["SSL_CERT_FILE"] = certifi.where()

sys.path.append(os.path.abspath(".."))

from src.preprocess import preprocess_text

app = Flask(__name__)

model = joblib.load("../model/logistic_model.pkl")
vectorizer = joblib.load("../model/vectorizer.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        news_text = request.form["news"]

        processed_text = preprocess_text(news_text)
        vectorized_text = vectorizer.transform([processed_text])

        result = model.predict(vectorized_text)[0]

        prediction = "REAL" if result == 1 else "FAKE"

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)
