import csv
from datetime import datetime
import os

LOG_FILE = "logs/alerts.csv"

def setup_logger():
    if not os.path.exists("logs"):
        os.makedirs("logs")
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "Source IP", "Attack Type", "Details"])

def log_alert(src_ip, attack_type, details):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, src_ip, attack_type, details])
    print(f"\033[91m[!] ALERT: {attack_type} | Source: {src_ip} | {timestamp}\033[0m")