# ⚙️ ChainShield — Setup Guide

## Quick Start (Step-by-Step)

### 1. Install Python libraries
```bash
pip install -r requirements.txt
```

### 2. Install Node dependencies
```bash
npm install
```

### 3. Open Ganache
- Launch **Ganache** desktop app
- Click **Quickstart Ethereum**
- Wait for accounts screen
- Go to Settings → copy the **Mnemonic**

### 4. Update hardhat.config.js
Paste the copied mnemonic into `hardhat.config.js` under the ganache network config.

### 5. Deploy smart contract
```bash
npx hardhat run scripts/deploy.js --network ganache
```
Copy the printed contract address → paste into `data/contract_address.txt`

### 6. Start the dashboard
```bash
python dashboard.py
```
Open → http://127.0.0.1:5000

### 7. Start packet monitor (new terminal, run as admin)
```bash
python scripts/packet_monitor.py
```

### 8. Run demo attacks (PowerShell as Admin)
```bash
cd "C:\Users\YOUR_USERNAME\Desktop\ChainShield"
python attack_test.py
```

### 9. Verify firewall rules
```bash
netsh advfirewall firewall show rule name=all | findstr ChainShield
```

---

## After Demo — Cleanup

```bash
netsh advfirewall firewall delete rule name="ChainShield_Block_192.168.1.100"
```

---

## Ganache Config Reference

| Setting | Value |
|---|---|
| RPC Server | http://127.0.0.1:7545 |
| Network ID | 1337 |
| Accounts | 10 × 100 ETH |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| Contract deploy fails | Make sure Ganache is running and mnemonic in hardhat.config.js is current |
| Packet monitor needs permission | Run terminal as Administrator (Windows) or `sudo` (Linux) |
| Web3 connection error | Check `data/contract_address.txt` has correct deployed address |
| Dashboard not loading | Make sure port 5000 is free, Flask is installed |
| model.pkl not found | Run `python ml/train_model.py` first |
