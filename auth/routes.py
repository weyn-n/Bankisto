from flask import Blueprint, request, jsonify

from auth.forms import validate_signup
from auth.services import create_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/auth/signin", methods=["POST"])
def signin():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    # TODO: проверка пользователя
    return jsonify({"message": "signin received", "username": username}), 200


@auth_bp.route("/auth/signup", methods=["POST"])
def signup():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    terms = request.form.get("terms")

    errors = validate_signup(username, password)
    if errors:
        return jsonify({"errors": errors}), 400
    if not terms:
        return jsonify({"error": "you must accept the terms"}), 400

    create_user(username, password)
    return jsonify({"message": "signup successful", "username": username}), 201