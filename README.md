# 📊 Network Security Monitor

A real-time network security monitoring tool that scans your local network, detects connected devices, identifies manufacturers, and generates security alerts for new connections.

## Features
- Detects all devices connected to your local network
- Identifies device manufacturer via MAC address
- Resolves hostnames
- Stores device history in SQLite database
- Alerts when new devices connect
- Auto-refresh every 30 seconds
- Manual scan button

## Tech Stack
- Python 3
- Flask
- Scapy (network scanning)
- SQLite
- Chart.js
- HTML/CSS

## Requirements
- Npcap (Windows) or libpcap (Linux/Mac)
- Run as administrator

## How to run

git clone https://github.com/ljaenn04/network-monitor.git
cd network-monitor
pip install flask scapy requests
python app.py

Then open http://127.0.0.1:5000 in your browser.

## Disclaimer
This tool is for educational purposes and authorized network monitoring only.
