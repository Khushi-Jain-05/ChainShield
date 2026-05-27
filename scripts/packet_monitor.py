import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scapy.all import sniff, IP, TCP, UDP, ICMP
from collections import defaultdict
import time

from detection.ids_detection import detect_attack
from attack_logger import log_attack
from reputation_system import update_reputation
from firewall_blocker import block_ip
from alert_system import broadcast_alert

# Track per-IP stats for feature extraction
ip_stats = defaultdict(lambda: {
    "packet_count": 0,
    "byte_count": 0,
    "port_set": set(),
    "syn_count": 0,
    "ack_count": 0,
    "fin_count": 0,
    "rst_count": 0,
    "icmp_count": 0,
    "udp_count": 0,
    "tcp_count": 0,
    "first_seen": time.time(),
    "last_seen": time.time(),
})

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

def extract_features(ip, stats):
    duration = max(stats["last_seen"] - stats["first_seen"], 0.001)
    pkt_rate = stats["packet_count"] / duration
    byte_rate = stats["byte_count"] / duration
    unique_ports = len(stats["port_set"])

    # Build a 42-feature vector matching your training data structure
    features = [
        stats["packet_count"],          # 0  total packets
        stats["byte_count"],            # 1  total bytes
        pkt_rate,                       # 2  packet rate
        byte_rate,                      # 3  byte rate
        duration,                       # 4  connection duration
        stats["tcp_count"],             # 5  TCP packets
        stats["udp_count"],             # 6  UDP packets
        stats["icmp_count"],            # 7  ICMP packets
        stats["syn_count"],             # 8  SYN flags
        stats["ack_count"],             # 9  ACK flags
        stats["fin_count"],             # 10 FIN flags
        stats["rst_count"],             # 11 RST flags
        unique_ports,                   # 12 unique destination ports
        1 if unique_ports > 100 else 0, # 13 port scan indicator
        1 if pkt_rate > 100 else 0,     # 14 high rate indicator
        stats["syn_count"] / max(stats["packet_count"], 1),  # 15 SYN ratio
        stats["ack_count"] / max(stats["packet_count"], 1),  # 16 ACK ratio
        stats["rst_count"] / max(stats["packet_count"], 1),  # 17 RST ratio
        stats["byte_count"] / max(stats["packet_count"], 1), # 18 avg packet size
        min(stats["packet_count"], 100),                     # 19 capped packet count
        min(unique_ports, 100),                              # 20 capped port count
        min(pkt_rate, 1000),                                 # 21 capped packet rate
    ] + [0] * 20  # 22-41: padding to reach 42 features

    return features[:42]

def process_packet(packet):
    if not packet.haslayer(IP):
        return

    src = packet[IP].src
    dst = packet[IP].dst
    size = len(packet)
    now = time.time()

    # Skip loopback
    if src.startswith("127.") or src.startswith("0."):
        return

    stats = ip_stats[src]
    stats["packet_count"] += 1
    stats["byte_count"] += size
    stats["last_seen"] = now

    # TCP features
    if packet.haslayer(TCP):
        stats["tcp_count"] += 1
        flags = packet[TCP].flags
        stats["port_set"].add(packet[TCP].dport)
        if flags & 0x02: stats["syn_count"] += 1
        if flags & 0x10: stats["ack_count"] += 1
        if flags & 0x01: stats["fin_count"] += 1
        if flags & 0x04: stats["rst_count"] += 1

    # UDP features
    elif packet.haslayer(UDP):
        stats["udp_count"] += 1
        stats["port_set"].add(packet[UDP].dport)

    # ICMP features
    elif packet.haslayer(ICMP):
        stats["icmp_count"] += 1

    print(f"[PACKET] {src} -> {dst} | size: {size}B | pkts: {stats['packet_count']}")

    # Run detection every 10 packets per IP
    if stats["packet_count"] % 10 == 0:
        features = extract_features(src, stats)
        attack = detect_attack(features)

        if attack != 0:
            attack_name = ATTACK_LABELS.get(int(attack), f"Unknown-{attack}")
            print(f"\n[ALERT] {attack_name} detected from {src}!")

            risk = update_reputation(src)
            hash_value, timestamp = log_attack(src, attack_name)
            broadcast_alert(src, attack_name)

            if risk > 3:
                print(f"[FIREWALL] Blocking {src} — risk score: {risk}")
                block_ip(src)

            # Reset stats after detection to avoid re-alerting same burst
            ip_stats[src] = {
                "packet_count": 0,
                "byte_count": 0,
                "port_set": set(),
                "syn_count": 0,
                "ack_count": 0,
                "fin_count": 0,
                "rst_count": 0,
                "icmp_count": 0,
                "udp_count": 0,
                "tcp_count": 0,
                "first_seen": time.time(),
                "last_seen": time.time(),
            }

if __name__ == "__main__":
    print("=" * 50)
    print("  ChainShield — Live Packet Monitor")
    print("  Monitoring all network interfaces...")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    sniff(prn=process_packet, store=False, filter="ip")