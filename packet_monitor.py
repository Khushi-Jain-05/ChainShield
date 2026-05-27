from scapy.all import sniff
from ids_detection import analyze_packet

def process_packet(packet):

    if packet.haslayer("IP"):

        src = packet["IP"].src

        print("Packet from:", src)

        analyze_packet(src)

print("Monitoring network...")

sniff(prn=process_packet, store=False)