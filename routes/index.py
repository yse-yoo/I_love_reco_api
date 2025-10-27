from flask import Blueprint, jsonify
from datetime import datetime

index_bp = Blueprint("index", __name__)

# GET /api/
@index_bp.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Welcome to the I❤️RECO API",
        "version": "1.0.0",
        "status": "running",
        "time": datetime.utcnow().isoformat() + "Z"
    })


# GET /api/ping
@index_bp.route("/ping", methods=["GET"])
def ping():
    return jsonify({"pong": True})


# GET /api/info
@index_bp.route("/info", methods=["GET"])
def info():
    return jsonify({
        "service": "I❤️RECO",
        "author": "Your App",
        "description": "Emotion-based recommendation API",
        "docs": "https://yourdocs.example.com"
    })
