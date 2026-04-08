from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return "Even-Odd Model Running"

@app.route("/predict", methods=["POST"])
def predict():
    num = request.json["number"]
    pred = model.predict([[num]])

    return jsonify({"result": int(pred[0])})

app.run(host="0.0.0.0", port=5000)