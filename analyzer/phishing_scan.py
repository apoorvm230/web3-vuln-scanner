import json
import requests

def load_blacklist():
    with open("analyzer/phishing_blacklist.json", "r") as f:
        return json.load(f)

def scan_phishing(wallet, api_key):
    blacklist = load_blacklist()
    url = "https://api.etherscan.io/api"

    params = {
        "module": "account",
        "action": "txlist",
        "address": wallet,
        "page": 1,
        "offset": 50,
        "sort": "desc",
        "apikey": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    findings = []

    if data["status"] == "1":
        for tx in data["result"]:
            to_addr = tx["to"].lower()
            if to_addr in blacklist:
                findings.append({
                    "contract": to_addr,
                    "reason": blacklist[to_addr],
                    "txHash": tx["hash"],
                    "risk": "HIGH"
                })

    return findings
