from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt
from models.user import User
from extensions import db

auth_bp = Blueprint("auth", __name__)

# POST /api/register
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    user = User(
        username=data["username"],
        email=data["email"].lower(),
        mbti_type=data.get("mbti_type"),
        city=data.get("city"),
    )
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "registered"})

# POST /api/login
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    user = User.query.filter_by(email=data["email"].lower()).first()
    if not user or not user.check_password(data["password"]):
        return jsonify({"error": "login failed"}), 401

    token = create_access_token(identity=str(user.id), additional_claims={
        "email": user.email,
        "username": user.username,
        "city": user.city,
        "mbti_type": user.mbti_type,
    })

    return jsonify({"token": token})
