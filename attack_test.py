import random
from detection.ids_detection import detect_attack
from reputation_system import update_reputation
from attack_logger import log_attack
from firewall_blocker import block_ip
from alert_system import broadcast_alert

# Map model class numbers to attack names
ATTACK_LABELS = {
    0:  "Normal",
    1:  "DoS",
    2:  "DDoS",
    3:  "Port Scan",
    4:  "Brute Force",
    5:  "Probe",
    6:  "R2L",
    7:  "U2R",
    8:  "Backdoor",
    9:  "Worm",
    10: "Shellcode",
    11: "Neptune",
    12: "Smurf",
    13: "Pod",
    14: "Satan",
    15: "IPSweep",
    16: "PortSweep",
    17: "Land Attack",
    18: "DDoS",
    19: "Teardrop",
    20: "Port Scan",
    21: "Brute Force"
}

ip = "192.168.1.100"

print("Simulating traffic...")

for i in range(10):
    feature_row = [random.randint(0, 100) for _ in range(42)]
    attack = detect_attack(feature_row)

    if attack != 0:
        attack_name = ATTACK_LABELS.get(int(attack), f"Unknown-{attack}")
        print(f"Attack detected: {attack_name} (class {attack})")

        risk = update_reputation(ip)
        hash_value, timestamp = log_attack(ip, attack_name)
        broadcast_alert(ip, attack_name)

        if risk > 3:
            block_ip(ip)