import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("network.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        mac TEXT UNIQUE,
        hostname TEXT,
        vendor TEXT,
        first_seen TEXT,
        last_seen TEXT
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT,
        timestamp TEXT
    )''')
    conn.commit()
    conn.close()

def save_devices(devices):
    conn = sqlite3.connect("network.db")
    c = conn.cursor()
    new_devices = []

    for d in devices:
        existing = c.execute(
            "SELECT * FROM devices WHERE mac = ?", (d["mac"],)
        ).fetchone()

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if not existing:
            c.execute('''INSERT INTO devices (ip, mac, hostname, vendor, first_seen, last_seen)
                         VALUES (?, ?, ?, ?, ?, ?)''',
                      (d["ip"], d["mac"], d["hostname"], d["vendor"], now, now))
            new_devices.append(d)
            add_alert(c, f"Nuevo dispositivo detectado: {d['ip']} ({d['vendor']})")
        else:
            c.execute('''UPDATE devices SET ip=?, hostname=?, last_seen=?
                         WHERE mac=?''',
                      (d["ip"], d["hostname"], now, d["mac"]))

    conn.commit()
    conn.close()
    return new_devices

def get_devices():
    conn = sqlite3.connect("network.db")
    c = conn.cursor()
    devices = c.execute(
        "SELECT ip, mac, hostname, vendor, first_seen, last_seen FROM devices"
    ).fetchall()
    conn.close()
    return [{"ip": d[0], "mac": d[1], "hostname": d[2],
             "vendor": d[3], "first_seen": d[4], "last_seen": d[5]}
            for d in devices]

def add_alert(c, message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO alerts (message, timestamp) VALUES (?, ?)",
              (message, now))

def get_alerts():
    conn = sqlite3.connect("network.db")
    c = conn.cursor()
    alerts = c.execute(
        "SELECT message, timestamp FROM alerts ORDER BY id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return [{"message": a[0], "timestamp": a[1]} for a in alerts]