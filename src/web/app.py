"""
Flask web client for the computing-history agent.

Run:
    az login
    python src/web/app.py
Then open http://127.0.0.1:5000

Note: this uses a single shared AgentClient, so the conversation history is
global. That is fine for a local, single-user learning app. For multiple users
you would keep a separate history per session.
"""

import os
import sys
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

# Make src/ importable regardless of where the app is launched from.
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from agent_client import AgentClient  # noqa: E402

load_dotenv()

app = Flask(__name__)
client = AgentClient()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_input = (data.get("message") or "").strip()
    if not user_input:
        return jsonify({"error": "Empty message"}), 400

    try:
        reply = client.send_message(user_input)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    return jsonify({"reply": reply})


@app.route("/reset", methods=["POST"])
def reset():
    client.reset()
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
