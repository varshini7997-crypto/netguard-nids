import random
import requests

FAKE_IPS = [
    "192.168.1.101", "10.0.0.55", "172.16.0.23",
    "203.0.113.45", "198.51.100.12", "185.220.101.5",
    "45.33.32.156", "91.108.4.0", "104.21.14.101"
]

FAKE_PORTS = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080, 8443]

def simulate_port_scan(base_url):
    ip = random.choice(FAKE_IPS)
    for port in random.sample(FAKE_PORTS, 10):
        requests.post(f"{base_url}/api/detect/port-scan", json={"ip": ip, "port": port})

def simulate_brute_force(base_url):
    ip = random.choice(FAKE_IPS)
    for _ in range(6):
        requests.post(f"{base_url}/api/detect/brute-force", json={"ip": ip})

def simulate_flood(base_url):
    ip = random.choice(FAKE_IPS)
    for _ in range(55):
        requests.post(f"{base_url}/api/detect/flood", json={"ip": ip})