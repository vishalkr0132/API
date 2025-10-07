from flask import Flask, request, jsonify

app = Flask(__name__)

# WARNING: In-memory store is ephemeral on Vercel serverless functions!
token_store = {}

@app.route('/')
def home():
    return '✅ Flask App is running on Vercel!'

@app.route('/callback')
def callback():
    """Receive authCode and userId from AliceBlue login redirect"""
    auth_code = request.args.get('authCode')
    user_id = request.args.get('userId')

    if not auth_code or not user_id:
        return jsonify({"error": "Missing authCode or userId"}), 400

    # Store token (ephemeral; will reset between serverless invocations)
    token_store["auth_code"] = auth_code
    token_store["user_id"] = user_id

    return jsonify({"message": "Token received successfully!"})

@app.route('/get_token')
def get_token():
    """Allow your AliceBlue script to retrieve the stored token"""
    if "auth_code" in token_store and "user_id" in token_store:
        return jsonify(token_store)
    return jsonify({"error": "No token available yet"}), 404

# Vercel serverless requires 'app' to be the variable exposed
app = app
