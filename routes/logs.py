from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import Log
from extensions import db

logs_bp = Blueprint("logs", __name__)

# GET /api/logs
@logs_bp.route("/logs", methods=["GET"])
@jwt_required()
def get_logs():
    user_id = int(get_jwt_identity())
    logs = (Log.query
        .filter_by(user_id=user_id)
        .order_by(Log.timestamp.desc())
    )
    return jsonify([{
        "id": l.id,
        "message": l.message,
        "role": l.role,
        "timestamp": l.timestamp.isoformat(),
    } for l in logs])