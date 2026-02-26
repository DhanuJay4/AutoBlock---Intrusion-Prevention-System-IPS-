import os
from scapy.all import sniff, IP, TCP
from collections import defaultdict
from logger import log_alert, setup_logger

# Configuration
THRESHOLD = 30 
ip_track = defaultdict(int)
blocked_ips = set() 

def analyze_packet(packet):
    if packet.haslayer(IP) and packet.haslayer(TCP):
        if packet[TCP].flags == 'S':  # Detect SYN packets
            src_ip = packet[IP].src
            
            if src_ip in blocked_ips:
                return

            ip_track[src_ip] += 1
            
            if ip_track[src_ip] > THRESHOLD:
                log_alert(src_ip, "IPS BLOCK TRIGGERED", f"Scan detected: {ip_track[src_ip]} SYNs")
                
                # Active Response: Block via iptables
                os.system(f"iptables -A INPUT -s {src_ip} -j DROP")
                print(f"\033[91m[!] IPS ACTION: Firewall rule added. {src_ip} is now BLOCKED.\033[0m")
                
                blocked_ips.add(src_ip)
                ip_track[src_ip] = 0 

def start_ips():
    setup_logger()
    print("[*] IPS Active. Monitoring and blocking malicious traffic...")
    # Change iface to "eth0" or "wlan0" for live network monitoring
    sniff(iface="lo", filter="tcp", prn=analyze_packet, store=0)

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[!] Error: This script must be run as root/sudo to modify firewall rules.")
    else:
        start_ips()