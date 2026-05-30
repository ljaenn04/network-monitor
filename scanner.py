import scapy.all as scapy
import requests
import socket

def get_vendor(mac):
    try:
        mac_clean = mac.replace(":", "").upper()[:6]
        r = requests.get(f"https://api.macvendors.com/{mac_clean}", timeout=3)
        if r.status_code == 200:
            return r.text
    except:
        pass
    return "Unknown"

def scan_network(ip_range):
    devices = []
    try:
        arp = scapy.ARP(pdst=ip_range)
        ether = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = ether / arp
        result = scapy.srp(packet, timeout=3, verbose=False)[0]

        for sent, received in result:
            try:
                hostname = socket.gethostbyaddr(received.psrc)[0]
            except:
                hostname = "Unknown"

            vendor = get_vendor(received.hwsrc)

            devices.append({
                "ip": received.psrc,
                "mac": received.hwsrc,
                "hostname": hostname,
                "vendor": vendor
            })
    except Exception as e:
        print(f"Error scanning: {e}")

    return devices

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.1"

def get_ip_range():
    local_ip = get_local_ip()
    parts = local_ip.split(".")
    return f"{parts[0]}.{parts[1]}.{parts[2]}.0/24"