import os
from pathlib import Path

from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

latest_text = ""


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.route("/", methods=["GET"])
def home():
    return send_file(Path(__file__).with_name("index.html"))


@app.route("/send", methods=["POST"])
@app.route("/send", methods=["OPTIONS"])
def send_text():
    global latest_text

    if request.method == "OPTIONS":
        return ("", 204)

    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()
    latest_text = text

    return jsonify({"status": "ok", "stored": bool(text)})


@app.route("/get", methods=["GET"])
def get_text():
    global latest_text

    text_to_send = latest_text
    latest_text = ""

    return jsonify({"text": text_to_send})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
