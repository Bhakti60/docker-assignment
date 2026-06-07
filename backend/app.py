from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
submitted_data = []
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Flask backend is running"})

@app.route("/submit", methods=["POST"])
def submit_form():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "All fields are required"}), 400

    submitted_data.append({
        "name": name,
        "email": email
    })

    return jsonify({
        "message": "Data submitted successfully",
        "data": submitted_data
    }), 200

@app.route("/api", methods=["GET"])
def get_data():
    return jsonify(submitted_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)