from flask import Flask, request, jsonify
from analyzer import analyze_issue

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.json

    result = analyze_issue(
        data["status"]
    )

    return jsonify(result)

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )