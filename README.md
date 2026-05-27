# 🛡️ ChainShield

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Blockchain](https://img.shields.io/badge/Blockchain-Ethereum-purple)
![License](https://img.shields.io/badge/License-MIT-green)

### Blockchain-Based Distributed Network Defense Framework


---

## 🔍 What is ChainShield?

ChainShield is a real-time network intrusion detection and automated response system that bridges **machine learning** and **blockchain technology**.

It watches live network traffic, detects attacks using a Random Forest ML model, cryptographically hashes each attack record (SHA256), stores it permanently on an Ethereum smart contract, and automatically blocks repeat attackers via Windows Firewall — all visible through a live Flask dashboard.

> **One line:** ChainShield watches network traffic, detects attacks with ML, stores tamper-proof evidence on blockchain, scores attacker reputation, and auto-blocks threats.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 📡 Packet Monitoring | Captures live network traffic using Scapy |
| 🤖 ML-Based IDS | Random Forest classifier — 42 features, 22 attack categories |
| 🔐 SHA256 Hashing | Tamper-proof fingerprint of every attack record |
| ⛓️ Blockchain Logging | Immutable evidence stored on Ethereum via smart contract |
| 🏆 Reputation Scoring | Per-IP cumulative risk score to track repeat attackers |
| 🔥 Auto Firewall Blocking | Real Windows Firewall rule created when risk score > 3 |
| 🚨 Alert System | Instant console alerts on detection |
| 📊 Live Dashboard | Flask web UI at `localhost:5000` showing all events |

---

## 🧱 Architecture & Flow

```
Live Network Traffic
        ↓
packet_monitor.py  ← "the watcher" — reads packets, extracts 42 features
        ↓
ids_detection.py   ← "the brain" — Random Forest ML model classifies traffic
        ↓
   Attack Detected?
   ┌────┴────────────┐
   No              Yes
   ↓                ↓
  Log Normal    attack_logger.py  ← SHA256 hash created, saved to logs.json
                    ↓
             blockchain_logger.py ← sends IP + type + timestamp + hash to Ganache
                    ↓
           AttackRegistry.sol     ← smart contract stores record permanently on-chain
                    ↓
           reputation_system.py   ← IP risk score incremented
                    ↓
              score > 3?
           ┌────┴────┐
           No       Yes
           ↓         ↓
         Alert   firewall_blocker.py  ← netsh advfirewall blocks attacker IP
           ↓
    alert_system.py + dashboard.py  ← admin sees everything in real time
```

---

## 📁 Project Structure

```
ChainShield/
│
├── blockchain/
│   └── AttackRegistry.sol          # Solidity smart contract (source)
│
├── contracts/
│   └── AttackRegistry.sol          # Hardhat working copy
│
├── data/
│   ├── blocked_ips.json            # Currently blocked IPs
│   ├── contract_abi.json           # ABI for Web3.py to call contract
│   ├── contract_address.txt        # Deployed contract address (update after deploy)
│   ├── logs.json                   # Local attack event logs
│   └── network_dataset.csv         # NSL-KDD dataset used for ML training
│
├── detection/
│   └── ids_detection.py            # IDS engine — runs ML model on live traffic
│
├── ignition/modules/
│   └── Lock.js                     # Hardhat Ignition deployment module
│
├── ml/
│   ├── model.pkl                   # ⚠️ NOT in repo (737MB) — run train_model.py to generate
│   └── train_model.py              # Script to train/retrain model
│
├── network/
│   ├── client.py                   # Network client simulation
│   └── server.py                   # Network server simulation
│
├── scripts/
│   ├── deploy.js                   # Hardhat deploy script for smart contract
│   └── packet_monitor.py           # Packet capture (scripts copy)
│
├── test/
│   └── Lock.js                     # Hardhat smart contract tests
│
├── alert_system.py                 # Console alerts on attack detection
├── attack_logger.py                # Hashes attack data, writes to logs.json
├── attack_test.py                  # Simulates fake attacks for demo/testing
├── blockchain_logger.py            # Sends attack records to blockchain via Web3.py
├── dashboard.py                    # Flask dashboard — http://127.0.0.1:5000
├── deploy_contract.py              # Python alternative for contract deployment
├── firewall_blocker.py             # Creates Windows Firewall block rules
├── hardhat.config.js               # Hardhat + Ganache network config
├── packet_monitor.py               # Root packet monitor (main entry point)
├── reputation_system.py            # Tracks per-IP risk scores
├── requirements.txt                # Python dependencies
├── package.json                    # Node.js dependencies
├── .env.example                    # Template for .env (safe to share)
├── .gitignore                      # Files excluded from Git
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.13+
- Node.js 16+
- [Ganache v2.7.1](https://trufflesuite.com/ganache/) (desktop app)
- Hardhat v2.22.0

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ChainShield.git
cd ChainShield
```

### Step 2 — Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Install Node Dependencies

```bash
npm install
```

### Step 4 — Start Ganache

1. Open the **Ganache** desktop app
2. Click **Quickstart Ethereum**
3. Wait for the accounts screen (10 accounts × 100 ETH)
4. Copy the **mnemonic** shown in Settings

### Step 5 — Configure Environment

Create a `.env` file in the project root:

```
MNEMONIC="your twelve word ganache mnemonic phrase here"
```

> ⚠️ Copy your mnemonic from **Ganache → Settings → Mnemonic**. Never share or upload this file.

The `.env.example` file in the repo shows the format. `hardhat.config.js` reads the mnemonic automatically from `.env` via `process.env.MNEMONIC`.

Ganache default settings:
- RPC: `http://127.0.0.1:7545`
- Network ID: `1337`

### Step 6 — Deploy the Smart Contract

```bash
npx hardhat run scripts/deploy.js --network ganache
```

Copy the deployed contract address into `data/contract_address.txt`.

### Step 7 — Train the ML Model (**Required — model.pkl not included**)

```bash
python ml/train_model.py
```

> ⚠️ `model.pkl` is **not included** in this repo (737MB — exceeds GitHub limit). You must run this step before the system can detect attacks.

---

## ▶️ Running the System

Open **4 separate terminals** (run each in its own window):

**Terminal 1 — Start the Dashboard**
```bash
python dashboard.py
```
Open browser → `http://127.0.0.1:5000`

**Terminal 2 — Start Packet Monitor** *(may need admin/sudo)*
```bash
python scripts/packet_monitor.py
```

**Terminal 3 — Run Demo Attack Test** *(PowerShell as Admin on Windows)*
```bash
cd "C:\Users\YOUR_USERNAME\Desktop\ChainShield"
python attack_test.py
```

**Terminal 4 — Verify Firewall Rules**
```bash
netsh advfirewall firewall show rule name=all | findstr ChainShield
```

---

## 🔗 Smart Contract — AttackRegistry.sol

```solidity
contract AttackRegistry {
    struct Attack {
        string ip;
        string attackType;
        string timestamp;
        string hash;
    }

    function recordAttack(string ip, string attackType, string timestamp, string hash) public
    function getAttack(uint index) public view returns (Attack)
    function getAttackCount() public view returns (uint)
}
```

Every detected attack creates an Ethereum transaction with:
- Sender address
- Block number
- Gas used
- Transaction hash (verifiable on Ganache)

---

## 🤖 ML Model Details

| Property | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Dataset | NSL-KDD (network_dataset.csv) |
| Features | 42 network traffic features |
| Classes | 22 attack categories |
| Output file | ml/model.pkl — **not in repo, generate locally** |

**Attack categories detected:** Normal, DoS, DDoS, Port Scan, Brute Force, Probe, Neptune, Land Attack, and 14 more.

**Why Random Forest?** — Multiple decision trees vote on each packet. Majority vote wins. High accuracy, handles many features well, resists overfitting.

---

## 🧹 Cleanup After Demo

To remove firewall rules created during testing:

```bash
netsh advfirewall firewall delete rule name="ChainShield_Block_192.168.1.100"
```

---

## 🧪 Testing

```bash
# Smart contract unit tests
npx hardhat test

# Simulated attack demo (generates DDoS, Port Scan, Land Attack)
python attack_test.py
```

---

## 🔮 Future Scope

- IPFS integration for decentralized log storage
- Multi-node blockchain for distributed deployment
- Deep learning models for higher detection accuracy
- Email / SMS alert notifications
- Cloud deployment (AWS / Azure)

---

## 📄 License

[MIT](LICENSE)

---

## ⚠️ Disclaimer

ChainShield is built for **educational and authorized network security testing only**. Do not deploy on networks you do not own or have explicit written permission to monitor.

---

## 👨‍💻 Authors

**Khushi Jain** 

**Harshitha B**

**Kailas Krsna S**

**Gaurav Amin** 

School of Computer Science and Engineering,
RV University,
Bangalore, India

2025–26
