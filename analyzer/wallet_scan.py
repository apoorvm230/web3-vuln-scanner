import requests

def scan_wallet(address, api_key):
    url = "https://api.etherscan.io/api"

    params = {
        "module": "account",
        "action": "tokentx",
        "address": address,
        "page": 1,
        "offset": 50,
        "sort": "desc",
        "apikey": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    risky_approvals = []

    if data["status"] == "1":
        for tx in data["result"]:
            if tx["to"] == tx["contractAddress"]:
                risky_approvals.append({
                    "token": tx["tokenName"],
                    "spender": tx["to"],
                    "risk": "Possible Unlimited Approval"
                })

    return risky_approvals
