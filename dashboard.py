from flask import Flask, jsonify, render_template_string
from web3 import Web3
import json, os

app = Flask(__name__)

base = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(base, "data", "logs.json")

ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

abi_path = os.path.join(base, "data", "contract_abi.json")
with open(abi_path) as f:
    abi = json.load(f)

address_path = os.path.join(base, "data", "contract_address.txt")
with open(address_path) as f:
    contract_address = f.read().strip()

contract = web3.eth.contract(address=contract_address, abi=abi)

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>ChainShield — IDS Dashboard</title>
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Segoe UI', system-ui, sans-serif;
      background: #0d0f14;
      color: #e2e8f0;
      min-height: 100vh;
    }

    .topbar {
      background: #111318;
      border-bottom: 1px solid #1e2330;
      padding: 0 2rem;
      height: 56px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .topbar-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .logo-icon {
      width: 32px;
      height: 32px;
      background: #1a56db;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 16px;
      font-weight: 700;
      color: white;
    }

    .logo-text {
      font-size: 16px;
      font-weight: 600;
      color: #f1f5f9;
      letter-spacing: -0.3px;
    }

    .logo-sub {
      font-size: 11px;
      color: #64748b;
      letter-spacing: 0.5px;
      text-transform: uppercase;
    }

    .topbar-right {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .status-pill {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #0f2a1a;
      border: 1px solid #166534;
      border-radius: 20px;
      padding: 4px 12px;
      font-size: 12px;
      color: #4ade80;
      font-weight: 500;
    }

    .status-dot {
      width: 7px;
      height: 7px;
      background: #4ade80;
      border-radius: 50%;
      animation: pulse 2s infinite;
    }

    .chain-pill {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #0f1f3a;
      border: 1px solid #1e40af;
      border-radius: 20px;
      padding: 4px 12px;
      font-size: 12px;
      color: #60a5fa;
      font-weight: 500;
    }

    .chain-dot {
      width: 7px;
      height: 7px;
      background: #60a5fa;
      border-radius: 50%;
    }

    .chain-pill.error {
      background: #2a0f0f;
      border-color: #7f1d1d;
      color: #f87171;
    }
    .chain-pill.error .chain-dot { background: #f87171; }

    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }

    .refresh-time {
      font-size: 11px;
      color: #475569;
    }

    .main {
      padding: 2rem;
      max-width: 1400px;
      margin: 0 auto;
    }

    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      margin-bottom: 2rem;
    }

    .metric-card {
      background: #111318;
      border: 1px solid #1e2330;
      border-radius: 12px;
      padding: 1.25rem;
    }

    .metric-label {
      font-size: 11px;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 8px;
    }

    .metric-value {
      font-size: 28px;
      font-weight: 600;
      color: #f1f5f9;
      line-height: 1;
      margin-bottom: 4px;
    }

    .metric-sub {
      font-size: 12px;
      color: #475569;
    }

    .metric-card.blue .metric-value { color: #60a5fa; }
    .metric-card.red .metric-value { color: #f87171; }
    .metric-card.green .metric-value { color: #4ade80; }
    .metric-card.amber .metric-value { color: #fbbf24; }

    .grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 16px;
    }

    .panel {
      background: #111318;
      border: 1px solid #1e2330;
      border-radius: 12px;
      overflow: hidden;
    }

    .panel-header {
      padding: 1rem 1.25rem;
      border-bottom: 1px solid #1e2330;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .panel-title {
      font-size: 13px;
      font-weight: 600;
      color: #cbd5e1;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .panel-icon {
      width: 20px;
      height: 20px;
      border-radius: 5px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
    }

    .icon-red { background: #2a0f0f; color: #f87171; }
    .icon-blue { background: #0f1f3a; color: #60a5fa; }
    .icon-green { background: #0f2a1a; color: #4ade80; }

    .panel-count {
      font-size: 11px;
      background: #1e2330;
      color: #64748b;
      padding: 2px 8px;
      border-radius: 10px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 12px;
    }

    thead th {
      padding: 8px 14px;
      text-align: left;
      font-size: 10px;
      font-weight: 600;
      color: #475569;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      background: #0d0f14;
      border-bottom: 1px solid #1e2330;
    }

    tbody tr {
      border-bottom: 1px solid #161820;
      transition: background 0.1s;
    }

    tbody tr:hover { background: #161820; }
    tbody tr:last-child { border-bottom: none; }

    td {
      padding: 9px 14px;
      color: #94a3b8;
      vertical-align: middle;
    }

    td.ip {
      color: #e2e8f0;
      font-family: 'Courier New', monospace;
      font-size: 11px;
    }

    td.hash {
      font-family: 'Courier New', monospace;
      font-size: 10px;
      color: #475569;
    }

    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 10px;
      font-weight: 600;
      letter-spacing: 0.3px;
    }

    .badge-ddos { background: #2a0f0f; color: #f87171; border: 1px solid #7f1d1d; }
    .badge-portscan { background: #0f1f3a; color: #60a5fa; border: 1px solid #1e3a5f; }
    .badge-bruteforce { background: #2a1f0f; color: #fbbf24; border: 1px solid #7f4f1d; }
    .badge-landattack { background: #1f0f2a; color: #c084fc; border: 1px solid #5b1f7f; }
    .badge-probe { background: #0f2a1a; color: #4ade80; border: 1px solid #166534; }
    .badge-default { background: #1e2330; color: #94a3b8; border: 1px solid #2d3748; }

    .ts { color: #475569; font-size: 11px; }

    .empty-state {
      padding: 2rem;
      text-align: center;
      color: #334155;
      font-size: 13px;
    }

    .blockchain-full {
      margin-top: 16px;
    }

    @media (max-width: 900px) {
      .metrics-grid { grid-template-columns: repeat(2, 1fr); }
      .grid-2 { grid-template-columns: 1fr; }
    }
  </style>
  <script>setTimeout(() => location.reload(), 10000);</script>
</head>
<body>

<div class="topbar">
  <div class="topbar-left">
    <div class="logo-icon">CS</div>
    <div>
      <div class="logo-text">ChainShield</div>
      <div class="logo-sub">Blockchain Intrusion Detection</div>
    </div>
  </div>
  <div class="topbar-right">
    <div class="status-pill">
      <div class="status-dot"></div>
      System active
    </div>
    <div class="chain-pill {% if 'ERROR' in blockchain_status or 'DISCONNECTED' in blockchain_status %}error{% endif %}">
      <div class="chain-dot"></div>
      Blockchain: {{ blockchain_status }}
    </div>
    <div class="refresh-time">Auto-refresh: 10s</div>
  </div>
</div>

<div class="main">

  <div class="metrics-grid">
    <div class="metric-card blue">
      <div class="metric-label">Total attacks</div>
      <div class="metric-value">{{ total }}</div>
      <div class="metric-sub">All time detections</div>
    </div>
    <div class="metric-card red">
      <div class="metric-label">On-chain records</div>
      <div class="metric-value">{{ chain_total }}</div>
      <div class="metric-sub">Immutable blockchain logs</div>
    </div>
    <div class="metric-card amber">
      <div class="metric-label">Unique attackers</div>
      <div class="metric-value">{{ unique_ips }}</div>
      <div class="metric-sub">Distinct source IPs</div>
    </div>
    <div class="metric-card green">
      <div class="metric-label">Top attack type</div>
      <div class="metric-value" style="font-size:18px">{{ top_attack }}</div>
      <div class="metric-sub">Most frequent threat</div>
    </div>
  </div>

  <div class="grid-2">
    <div class="panel">
      <div class="panel-header">
        <div class="panel-title">
          <div class="panel-icon icon-red">!</div>
          Recent detections
        </div>
        <span class="panel-count">{{ logs|length }} entries</span>
      </div>
      {% if logs %}
      <table>
        <thead>
          <tr>
            <th>Source IP</th>
            <th>Attack type</th>
            <th>Timestamp</th>
            <th>Hash</th>
          </tr>
        </thead>
        <tbody>
          {% for log in logs %}
          <tr>
            <td class="ip">{{ log.ip }}</td>
            <td>
              {% set atype = log.attack_type.lower().replace(' ','') %}
              {% if atype == 'ddos' %}
                <span class="badge badge-ddos">{{ log.attack_type }}</span>
              {% elif atype == 'portscan' %}
                <span class="badge badge-portscan">{{ log.attack_type }}</span>
              {% elif atype == 'bruteforce' %}
                <span class="badge badge-bruteforce">{{ log.attack_type }}</span>
              {% elif atype == 'landattack' %}
                <span class="badge badge-landattack">{{ log.attack_type }}</span>
              {% else %}
                <span class="badge badge-default">{{ log.attack_type }}</span>
              {% endif %}
            </td>
            <td class="ts">{{ log.timestamp }}</td>
            <td class="hash">{{ log.hash[:16] }}...</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
      {% else %}
      <div class="empty-state">No attacks detected yet</div>
      {% endif %}
    </div>

    <div class="panel">
      <div class="panel-header">
        <div class="panel-title">
          <div class="panel-icon icon-blue">#</div>
          Blockchain records
        </div>
        <span class="panel-count">{{ chain_records|length }} on-chain</span>
      </div>
      {% if chain_records %}
      <table>
        <thead>
          <tr>
            <th>Source IP</th>
            <th>Type</th>
            <th>Timestamp</th>
            <th>Tx hash</th>
          </tr>
        </thead>
        <tbody>
          {% for r in chain_records %}
          <tr>
            <td class="ip">{{ r.ip }}</td>
            <td>
              {% set atype = r.type.lower().replace(' ','') %}
              {% if atype == 'ddos' %}
                <span class="badge badge-ddos">{{ r.type }}</span>
              {% elif atype == 'portscan' %}
                <span class="badge badge-portscan">{{ r.type }}</span>
              {% elif atype == 'bruteforce' %}
                <span class="badge badge-bruteforce">{{ r.type }}</span>
              {% elif atype == 'landattack' %}
                <span class="badge badge-landattack">{{ r.type }}</span>
              {% else %}
                <span class="badge badge-default">{{ r.type }}</span>
              {% endif %}
            </td>
            <td class="ts">{{ r.timestamp }}</td>
            <td class="hash">{{ r.hash[:16] }}...</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
      {% else %}
      <div class="empty-state">No blockchain records yet</div>
      {% endif %}
    </div>
  </div>

</div>
</body>
</html>
"""

@app.route("/")
def home():
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE) as f:
            try:
                logs = json.load(f)
            except:
                logs = []

    chain_records = []
    blockchain_status = "DISCONNECTED"
    try:
        if web3.is_connected():
            blockchain_status = "CONNECTED"
            count = contract.functions.getAttackCount().call()
            for i in range(count):
                ip, atype, ts, h = contract.functions.getAttack(i).call()
                chain_records.append({"ip": ip, "type": atype, "timestamp": ts, "hash": h})
    except Exception as e:
        blockchain_status = f"ERROR: {str(e)[:20]}"

    unique_ips = len(set(l["ip"] for l in logs)) if logs else 0

    from collections import Counter
    if logs:
        top_attack = Counter(l["attack_type"] for l in logs).most_common(1)[0][0]
    else:
        top_attack = "None"

    return render_template_string(
        DASHBOARD_HTML,
        logs=list(reversed(logs))[:20],
        chain_records=list(reversed(chain_records))[:20],
        total=len(logs),
        chain_total=len(chain_records),
        unique_ips=unique_ips,
        top_attack=top_attack,
        blockchain_status=blockchain_status
    )

@app.route("/api/logs")
def api_logs():
    if not os.path.exists(LOG_FILE):
        return jsonify([])
    with open(LOG_FILE) as f:
        return jsonify(json.load(f))

@app.route("/api/blockchain")
def api_blockchain():
    records = []
    try:
        if web3.is_connected():
            count = contract.functions.getAttackCount().call()
            for i in range(count):
                ip, atype, ts, h = contract.functions.getAttack(i).call()
                records.append({"ip": ip, "type": atype, "timestamp": ts, "hash": h})
    except Exception as e:
        return jsonify({"error": str(e)})
    return jsonify(records)

if __name__ == "__main__":
    app.run(debug=True, port=5000)