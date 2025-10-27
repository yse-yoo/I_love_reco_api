from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

me_bp = Blueprint("me", __name__)

# GET /api/me
@me_bp.route("/me", methods=["GET"])
@jwt_required()
def api_me():
    """
    ログインユーザーのプロフィール情報を JWT claims から返す。
    """
    user_id = int(get_jwt_identity())
    claims = get_jwt()

    return jsonify({
        "id": user_id,
        "email": claims.get("email"),
        "username": claims.get("username"),
        "city": claims.get("city"),
        "mbti_type": claims.get("mbti_type"),
    })