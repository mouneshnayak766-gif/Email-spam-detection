from flask import Flask, render_template, request, jsonify
import pickle
import re
import string

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\d+", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    email = clean_text(data["email"])

    x = vectorizer.transform([email]).toarray()
    prediction = model.predict(x)[0]

    return jsonify({"result": "spam" if prediction == 1 else "not-spam"})

if __name__ == "__main__":
    app.run(debug=True)
