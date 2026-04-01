from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

AUTH_FILE = "auth_code.json"

@app.route('/')
def home():
    return "AngelBot Auth सेवा Running 🚀"

@app.route('/callback')
def callback():
    auth_code = request.args.get('code')

    if not auth_code:
        return "No auth code received", 400

    data = {
        "auth_code": auth_code,
        "timestamp": datetime.utcnow().isoformat()
    }

    # Save auth code
    with open(AUTH_FILE, "w") as f:
        json.dump(data, f)

    return f"""
    <h2>✅ Login Successful</h2>
    <p>Auth code captured.</p>
    <p>You can now run your trading bot.</p>
    """

@app.route('/get-auth-code')
def get_auth_code():
    if not os.path.exists(AUTH_FILE):
        return jsonify({"error": "No auth code yet"}), 404

    with open(AUTH_FILE) as f:
        return jsonify(json.load(f))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)