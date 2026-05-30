from flask import Flask, render_template, jsonify
from scanner import scan_network, get_ip_range
from database import init_db, save_devices, get_devices, get_alerts
import threading
import time

app = Flask(__name__)

def background_scan():
    while True:
        try:
            ip_range = get_ip_range()
            devices = scan_network(ip_range)
            save_devices(devices)
        except Exception as e:
            print(f"Scan error: {e}")
        time.sleep(30)

@app.route("/")
def index():
    devices = get_devices()
    alerts = get_alerts()
    return render_template("index.html", devices=devices, alerts=alerts)

@app.route("/api/devices")
def api_devices():
    return jsonify(get_devices())

@app.route("/api/alerts")
def api_alerts():
    return jsonify(get_alerts())

@app.route("/api/scan")
def api_scan():
    try:
        ip_range = get_ip_range()
        devices = scan_network(ip_range)
        save_devices(devices)
        return jsonify({"status": "ok", "devices": get_devices()})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    init_db()
    t = threading.Thread(target=background_scan)
    t.daemon = True
    t.start()
    app.run(debug=True)