from flask import Flask, render_template, request, redirect, url_for
from model import predict_text

app = Flask(__name__)

# 🔹 URL checking function
def check_url(url):
    url = url.lower()
    suspicious_words = ["free", "win", "click", "offer", "login", "verify"]

    for word in suspicious_words:
        if word in url:
            return "Spam URL"

    if "http" not in url:
        return "Invalid URL"

    return "Safe URL"


# 🔹 Home page (GET only)
@app.route("/")
def home():
    prediction = request.args.get("prediction")
    url_result = request.args.get("url_result")
    active_tab = request.args.get("tab", "text")

    return render_template("index.html",
                           prediction=prediction,
                           url_result=url_result,
                           active_tab=active_tab)


# 🔹 Text prediction (POST → REDIRECT)
@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]
    result = predict_text(message)

    return redirect(url_for("home", prediction=result, tab="text"))


# 🔹 URL prediction (POST → REDIRECT)
@app.route("/check_url", methods=["POST"])
def url_predict():
    url = request.form["url"]
    result = check_url(url)

    return redirect(url_for("home", url_result=result, tab="url"))


if __name__ == "__main__":
    app.run(debug=True)