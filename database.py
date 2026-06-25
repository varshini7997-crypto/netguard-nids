from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class ThreatLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ip_address = db.Column(db.String(50), nullable=False)
    attack_type = db.Column(db.String(100), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    port = db.Column(db.Integer, nullable=True)
    country = db.Column(db.String(100), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "ip_address": self.ip_address,
            "attack_type": self.attack_type,
            "severity": self.severity,
            "port": self.port,
            "country": self.country or "Unknown",
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        }