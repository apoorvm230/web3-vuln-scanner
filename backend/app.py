import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS

# ================= CONFIG =================
ETHERSCAN_API_KEY = os.getenv("ETHERSCAN_API_KEY")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# Allow analyzer imports (outside backend)
sys.path.insert(0, PROJECT_ROOT)

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ================= IMPORTS =================
from analyzer.scanner import scan
from analyzer.wallet_scan import scan_wallet
from analyzer.phishing_scan import scan_phishing

from risk.decoder import decode_tx
from risk.intent import classify_intent
from risk.rules import assess_risk

# ================= APP INIT =================
app = Flask(__name__)
CORS(app)

# ---------------- TRANSACTION RISK ----------------
@app.route("/analyze-transaction", methods=["POST"])
def analyze_transaction():
    data = request.json
    calldata = data.get("calldata")

    if not calldata:
        return jsonify({"error": "calldata missing"}), 400

    decoded = decode_tx(calldata)
    intent = classify_intent(decoded)
    risk = assess_risk(intent)

    return jsonify({
        "decoded": decoded,
        "intent": intent,
        "risk": risk
    })


# ---------------- WALLET RISK ----------------
@app.route("/wallet-scan", methods=["POST"])
def wallet_scan_route():
    data = request.json
    wallet = data.get("wallet")

    if not wallet:
        return jsonify({"error": "Wallet address missing"}), 400

    risks = scan_wallet(wallet, ETHERSCAN_API_KEY)

    return jsonify({
        "wallet": wallet,
        "risks": risks,
        "risk_level": "HIGH" if risks else "LOW"
    })


# ---------------- PHISHING SCAN ----------------
@app.route("/phishing-scan", methods=["POST"])
def phishing_scan_route():
    data = request.json
    wallet = data.get("wallet")

    if not wallet:
        return jsonify({"error": "Wallet missing"}), 400

    findings = scan_phishing(wallet, ETHERSCAN_API_KEY)

    return jsonify({
        "wallet": wallet,
        "phishing_findings": findings
    })


# ---------------- CONTRACT SCAN ----------------
@app.route("/scan", methods=["POST"])
def scan_contract():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    result = scan(filepath)
    return jsonify(result)


# ================= ENTRY =================
if __name__ == "__main__":
    app.run(debug=True)
