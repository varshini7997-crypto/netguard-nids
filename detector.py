from collections import defaultdict
from datetime import datetime, timedelta

port_scan_tracker = defaultdict(list)
brute_force_tracker = defaultdict(list)
flood_tracker = defaultdict(list)

PORT_SCAN_THRESHOLD = 10
BRUTE_FORCE_THRESHOLD = 5
FLOOD_THRESHOLD = 50

def clean_old_timestamps(timestamps, seconds):
    cutoff = datetime.utcnow() - timedelta(seconds=seconds)
    return [t for t in timestamps if t > cutoff]

def detect_port_scan(ip, port):
    now = datetime.utcnow()
    port_scan_tracker[ip].append(now)
    port_scan_tracker[ip] = clean_old_timestamps(port_scan_tracker[ip], 5)
    if len(port_scan_tracker[ip]) >= PORT_SCAN_THRESHOLD:
        return {"ip_address": ip, "attack_type": "Port Scan", "severity": "Critical", "port": port}
    return None

def detect_brute_force(ip):
    now = datetime.utcnow()
    brute_force_tracker[ip].append(now)
    brute_force_tracker[ip] = clean_old_timestamps(brute_force_tracker[ip], 30)
    if len(brute_force_tracker[ip]) >= BRUTE_FORCE_THRESHOLD:
        return {"ip_address": ip, "attack_type": "Brute Force Login", "severity": "Critical", "port": 22}
    return None

def detect_flood(ip):
    now = datetime.utcnow()
    flood_tracker[ip].append(now)
    flood_tracker[ip] = clean_old_timestamps(flood_tracker[ip], 5)
    if len(flood_tracker[ip]) >= FLOOD_THRESHOLD:
        return {"ip_address": ip, "attack_type": "DDoS Flood", "severity": "Warning", "port": 80}
    return None