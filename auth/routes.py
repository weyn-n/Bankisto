from flask import Blueprint, request, jsonify

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/auth/signin", methods=["POST"])
def signin():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    # TODO: проверка пользователя (потом в services.py)
    return jsonify({"message": "signin received", "username": username}), 200


@auth_bp.route("/auth/signup", methods=["POST"])
def signup():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    terms = request.form.get("terms")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400
    if not terms:
        return jsonify({"error": "you must accept the terms"}), 400

    # TODO: создание пользователя (потом в services.py)
    return jsonify({"message": "signup received", "username": username}), 201