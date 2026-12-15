
from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))
cv = pickle.load(open("vectorizer.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        msg = request.form["message"]

        data = cv.transform([msg])

        result = model.predict(data)

        if result[0] == "spam":
            prediction = "Spam Email"
        else:
            prediction = "Not Spam Email"

    return render_template("index.html", prediction=prediction)

app.run(debug=True)
