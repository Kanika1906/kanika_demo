from flask import Flask, request, jsonify
from flask_cors import CORS
from analyzer import analyze_ingredients

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    ingredients = data.get("ingredients", "")
    skin_type = data.get("skinType", "normal")

    result = analyze_ingredients(ingredients, skin_type)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/")
def home():
    return "Backend is running 🚀"