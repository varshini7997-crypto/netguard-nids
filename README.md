# 🛡️ NetGuard — Network Intrusion Detection System

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=flat-square&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightblue?style=flat-square&logo=sqlite)
![Render](https://img.shields.io/badge/Deployed-Render-purple?style=flat-square)
![Status](https://img.shields.io/badge/Status-Live-brightgreen?style=flat-square)

A real-time **Network Intrusion Detection System (NIDS)** built with Python and Flask. NetGuard monitors network activity, detects common attack patterns, and displays live threat alerts on a dark-themed security dashboard.

## 🌐 Live Demo
👉 **[https://netguard-nids1.onrender.com](https://netguard-nids1.onrender.com)**

---

## ⚡ Features

- 🔍 **Port Scan Detection** — Detects rapid connection attempts across multiple ports
- 🔐 **Brute Force Detection** — Flags repeated failed login attempts from the same IP
- 🌊 **DDoS Flood Detection** — Identifies abnormally high traffic volume from a single source
- 🌍 **IP Geolocation** — Looks up attacker country in real time using IP-API
- 🚨 **Live Threat Dashboard** — Real-time threat log with severity badges (Critical / Warning)
- ⚡ **Attack Simulator** — Built-in simulator to trigger test attacks and see detection in action
- 📊 **Stats Panel** — Threats today, critical count, warning count updated live
- 🔄 **Auto Refresh** — Dashboard updates every 5 seconds automatically

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Database | SQLite + Flask-SQLAlchemy |
| Frontend | HTML, CSS, JavaScript |
| Detection Engine | Custom Python algorithms |
| IP Lookup | ip-api.com |
| Deployment | Render |
| Version Control | GitHub |

---

## 🔬 How Detection Works

### Port Scan Detection
Tracks connection attempts per IP address. If an IP hits **10+ different ports within 5 seconds**, it is flagged as a port scan with **Critical** severity.

### Brute Force Detection
Monitors login attempt frequency per IP. If an IP makes **5+ login attempts within 30 seconds**, it is flagged as a brute force attack with **Critical** severity.

### DDoS Flood Detection
Measures request volume per IP. If an IP sends **50+ requests within 5 seconds**, it is flagged as a DDoS flood with **Warning** severity.

---

## 📁 Project Structure
