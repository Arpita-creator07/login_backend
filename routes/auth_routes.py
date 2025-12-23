from flask import Blueprint, request, jsonify
from services.auth_service import (
    register_user,
    login_user,
    forgot_password,
    reset_password
)

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON received"}), 400

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    success = register_user(email, password)

    if not success:
        return jsonify({"error": "Email already registered"}), 409

    return jsonify({"message": "User registered successfully"}), 201

@auth.route("/login", methods=["POST"])
def login():
    data = request.json
    success = login_user(data["email"], data["password"])
    return jsonify({"success": success})

@auth.route("/forgot-password", methods=["POST"])
def forgot():
    forgot_password(request.json["email"])
    return jsonify({"message": "OTP sent to email"})

@auth.route("/reset-password", methods=["POST"])
def reset():
    data = request.json
    success = reset_password(
        data["email"],
        data["otp"],
        data["new_password"]
    )
    return jsonify({"success": success})
