import hashlib
import time
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from blockchain_logger import send_to_blockchain

LOG_FILE = os.path.join(os.path.dirname(__file__), "data/logs.json")

def log_attack(ip, attack_type):
    timestamp = str(time.strftime("%Y-%m-%d %H:%M:%S"))
    log_data = ip + attack_type + timestamp
    hash_value = hashlib.sha256(log_data.encode()).hexdigest()

    # Save to local JSON
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except:
                logs = []

    logs.append({
        "ip": ip,
        "attack_type": attack_type,
        "timestamp": timestamp,
        "hash": hash_value
    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)

    # Send to blockchain
    send_to_blockchain(ip, attack_type, timestamp, hash_value)

    print(f"[LOGGED] {attack_type} from {ip} | Hash: {hash_value[:16]}...")
    return hash_value, timestamp