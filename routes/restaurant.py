from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from utils.restaurant import search_restaurants

restaurant_bp = Blueprint("restaurant", __name__)

# GET /api/find_restaurants
@restaurant_bp.route("/find_restaurants")
@jwt_required()
def find_restaurants():
    lat = request.args.get("lat")
    lon = request.args.get("lon")
    food = request.args.get("food")
    return jsonify(search_restaurants(lat, lon, food))
