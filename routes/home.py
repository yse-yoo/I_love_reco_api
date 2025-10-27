from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from utils.weather import get_weather

home_bp = Blueprint("home", __name__)

# GET /api/home
@home_bp.route("/home", methods=["GET"])
@jwt_required()
def home():
    claims = get_jwt()
    city = claims.get("city") or "Tokyo"
    weather, temp = get_weather(city)
    return jsonify({"city": city, "weather": weather, "temp": temp})
