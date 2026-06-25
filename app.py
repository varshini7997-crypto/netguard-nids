from flask import Flask, render_template, jsonify, request
from database import db, ThreatLog
from detector import detect_port_scan, detect_brute_force, detect_flood
import requests as req

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///netguard.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/detect/port-scan", methods=["POST"])
def api_port_scan():
    data = request.get_json()
    result = detect_port_scan(data["ip"], data.get("port", 0))
    if result:
        _save_threat(result)
    return jsonify({"detected": result is not None})

@app.route("/api/detect/brute-force", methods=["POST"])
def api_brute_force():
    data = request.get_json()
    result = detect_brute_force(data["ip"])
    if result:
        _save_threat(result)
    return jsonify({"detected": result is not None})

@app.route("/api/detect/flood", methods=["POST"])
def api_flood():
    data = request.get_json()
    result = detect_flood(data["ip"])
    if result:
        _save_threat(result)
    return jsonify({"detected": result is not None})

@app.route("/api/threats")
def api_threats():
    threats = ThreatLog.query.order_by(ThreatLog.timestamp.desc()).limit(50).all()
    return jsonify([t.to_dict() for t in threats])

@app.route("/api/stats")
def api_stats():
    from datetime import datetime
    from sqlalchemy import func
    today = datetime.utcnow().date()
    total_today = ThreatLog.query.filter(func.date(ThreatLog.timestamp) == today).count()
    critical = ThreatLog.query.filter_by(severity="Critical").count()
    warning = ThreatLog.query.filter_by(severity="Warning").count()
    return jsonify({"total_today": total_today, "critical": critical, "warning": warning})

@app.route("/api/simulate/<attack_type>", methods=["POST"])
def api_simulate(attack_type):
    from simulator import simulate_port_scan, simulate_brute_force, simulate_flood
    base = request.host_url.rstrip("/")
    if attack_type == "port-scan":
        simulate_port_scan(base)
    elif attack_type == "brute-force":
        simulate_brute_force(base)
    elif attack_type == "flood":
        simulate_flood(base)
    return jsonify({"status": "simulation started"})

def _save_threat(result):
    country = _get_country(result["ip_address"])
    threat = ThreatLog(
        ip_address=result["ip_address"],
        attack_type=result["attack_type"],
        severity=result["severity"],
        port=result.get("port"),
        country=country
    )
    db.session.add(threat)
    db.session.commit()

def _get_country(ip):
    try:
        r = req.get(f"http://ip-api.com/json/{ip}", timeout=2)
        if r.status_code == 200:
            return r.json().get("country", "Unknown")
    except:
        pass
    return "Unknown"

if __name__ == "__main__":
    app.run(debug=True)