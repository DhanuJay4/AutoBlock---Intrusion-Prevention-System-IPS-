# AutoBlock---Intrusion-Prevention-System-IPS
1. Project Structure
Organize your files like this in your GitHub repository:

Plaintext

  ├── logs/                   # Directory for alert files
  
    └── alerts.csv          # Example log (don't upload your actual logs)

  ├── main.py                 # Your IPS script (formerly sniffer.py)

  ├── logger.py               # The logging module

  └── README.md               # Project documentation



A lightweight, signature-based Intrusion Prevention System (IPS) built in Python. This tool monitors network traffic for reconnaissance patterns (like Stealth SYN scans) and automatically mitigates threats by updating the Linux firewall in real-time.



## 🛡️ Features
- **Real-time Traffic Sniffing:** Uses Scapy for deep packet inspection (DPI).
- **Automated Threat Mitigation:** Integrates with `iptables` to dynamically block malicious IP addresses.
- **Stealth Scan Detection:** Identifies anomalous TCP SYN flag patterns common in Nmap reconnaissance.
- **Event Logging:** Records all security incidents to a CSV file for forensic analysis.

## 🚀 How it Works
The system monitors the transport layer for specific TCP flag combinations. If a single source IP exceeds a defined threshold of SYN packets (indicating a port scan or SYN flood), the script executes a system-level command to `DROP` all incoming traffic from that IP.

## 🛠️ Installation & Usage
1. **Clone the repository:**
   ```bash
   git clone https://github.com/DhanuJay4/AutoBlock---Intrusion-Prevention-System-IPS-/
   AutoBlock---Intrusion-Prevention-System-IPS

## Install Dependencies:

Bash
sudo apt update
sudo apt install python3-scapy -y
Run the IPS:

Bash
sudo python3 main.py
🧪 Testing
You can test the prevention logic using Nmap:

Bash
# In a separate terminal
nmap -sS -p 1-1000 127.0.0.1
Check the firewall status to confirm the block:

Bash
sudo iptables -L -n
⚠️ Disclaimer
This project is for educational purposes. Ensure you have permission to monitor and block traffic on any network you test this on. Always remember to clear your iptables rules after testing on your own machine: sudo iptables -F.


---

### Next Steps
1. Create a new repository on GitHub named **"Python-IPS"**.
2. Upload these files.
3. **Important:** Take a screenshot of your terminal showing the red alerts and the `iptables` block, and upload it to your GitHub repository folder. You can then reference it in the README to prove the code works.
