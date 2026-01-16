# Web3 Vulnerability Scanner 

A security-focused Web3 analysis tool that helps identify malicious patterns **before a transaction is signed**.

## Features
-  Smart contract static analysis
-  Risk classification (LOW / MEDIUM / HIGH)
-  Wallet risk scanning using on-chain data
-  Phishing pattern detection
-  Web-based UI with REST API backend

## Tech Stack
- Backend: Python, Flask
- Frontend: HTML, CSS, JavaScript
- Blockchain: Ethereum
- APIs: Etherscan
- Security Focus: Web3, VAPT, Threat Detection

## How It Works
1. User inputs smart contract / wallet / transaction calldata
2. Backend decodes transaction intent
3. Risk rules analyze malicious patterns
4. Tool flags suspicious behavior before signing

## Setup
```bash
git clone https://github.com/<your-username>/web3-vuln-scanner.git
cd web3-vuln-scanner/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export ETHERSCAN_API_KEY=your_key_here
python app.py
