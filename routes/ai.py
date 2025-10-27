from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from utils.ai import generate_ai_result
from utils.log_util import insert_log

ai_bp = Blueprint("ai", __name__)

# POST /api/ai
@ai_bp.route("/ai", methods=["POST"])
@jwt_required()
def ai():
    user_id = int(get_jwt_identity())
    data = request.get_json() or {}
    mood = data.get("mood", "")

    insert_log(user_id, mood, "user")
    reply = generate_ai_result(mood)
    insert_log(user_id, reply, "assistant")

    return jsonify({"reply": reply})
