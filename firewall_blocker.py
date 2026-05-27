import subprocess
import json
import os

BLOCKED_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "blocked_ips.json")

def block_ip(ip):
    # Load already blocked IPs
    blocked = []
    if os.path.exists(BLOCKED_FILE):
        with open(BLOCKED_FILE) as f:
            try:
                blocked = json.load(f)
            except:
                blocked = []

    if ip in blocked:
        print(f"[FIREWALL] {ip} already blocked")
        return

    # Windows firewall block command
    rule_name = f"ChainShield_Block_{ip}"
    cmd = f'netsh advfirewall firewall add rule name="{rule_name}" dir=in action=block remoteip={ip}'
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)

    if result.returncode == 0:
        print(f"[FIREWALL] Blocked {ip} successfully")
        blocked.append(ip)
        with open(BLOCKED_FILE, "w") as f:
            json.dump(blocked, f, indent=2)
    else:
        print(f"[FIREWALL ERROR] Could not block {ip}: {result.stderr}")

def unblock_ip(ip):
    rule_name = f"ChainShield_Block_{ip}"
    cmd = f'netsh advfirewall firewall delete rule name="{rule_name}"'
    subprocess.run(cmd, shell=True)
    print(f"[FIREWALL] Unblocked {ip}")

    if os.path.exists(BLOCKED_FILE):
        with open(BLOCKED_FILE) as f:
            blocked = json.load(f)
        blocked = [x for x in blocked if x != ip]
        with open(BLOCKED_FILE, "w") as f:
            json.dump(blocked, f, indent=2)

def get_blocked_ips():
    if not os.path.exists(BLOCKED_FILE):
        return []
    with open(BLOCKED_FILE) as f:
        try:
            return json.load(f)
        except:
            return []