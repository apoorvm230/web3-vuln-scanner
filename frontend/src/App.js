import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [walletAddress, setWalletAddress] = useState(null);
  const [walletRisks, setWalletRisks] = useState(null);
  const [phishingFindings, setPhishingFindings] = useState(null);

  const connectWallet = async () => {
    if (!window.ethereum) {
      alert("MetaMask not installed");
      return;
    }

    const accounts = await window.ethereum.request({
      method: "eth_requestAccounts",
    });

    setWalletAddress(accounts[0]);
  };

  const handleFileChange = (e) => setFile(e.target.files[0]);

  const handleScan = async () => {
    if (!file) return alert("Upload Solidity file");

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    const res = await axios.post("http://127.0.0.1:5000/scan", formData);
    setResult(res.data);
    setLoading(false);
  };

  const scanWalletRisk = async () => {
    const res = await axios.post("http://127.0.0.1:5000/wallet-scan", {
      wallet: walletAddress,
    });
    setWalletRisks(res.data);
  };

  const scanPhishing = async () => {
    const res = await axios.post("http://127.0.0.1:5000/phishing-scan", {
      wallet: walletAddress,
    });
    setPhishingFindings(res.data.phishing_findings);
  };

  return (
    <div className="container">
      <div className="title">Web3 Vulnerability Scanner</div>

      <div className="card">
        <h3>Wallet Connection</h3>
        <button onClick={connectWallet}>Connect Wallet</button>
        {walletAddress && (
          <p className="wallet">Connected: {walletAddress}</p>
        )}
      </div>

      <div className="card">
        <h3>Wallet Security</h3>
        <button className="secondary" onClick={scanWalletRisk}>
          Scan Wallet Risk
        </button>
        <button className="danger" onClick={scanPhishing}>
          Scan Phishing Risk
        </button>

        {walletRisks && (
          <p className={walletRisks.risks.length ? "status-bad" : "status-good"}>
            Risk Level: {walletRisks.risk_level}
          </p>
        )}
      </div>

      <div className="card">
        <h3>Smart Contract Scan</h3>
        <input type="file" accept=".sol" onChange={handleFileChange} />
        <br /><br />
        <button onClick={handleScan}>Scan Contract</button>
        {loading && <p>Scanning...</p>}
      </div>

      {result && (
        <div className="card">
          <h3>Slither Report</h3>
          <pre>{result.slither || "No issues"}</pre>

          <h3>Mythril Report</h3>
          <pre>{result.mythril || "No issues"}</pre>
        </div>
      )}
    </div>
  );
}

export default App;
