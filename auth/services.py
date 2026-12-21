import json
from pathlib import Path

from werkzeug.security import generate_password_hash

USERS_FILE = Path(__file__).resolve().parent.parent / "users.json"


def load_users():
    if not USERS_FILE.exists():
        return {}
    with open(USERS_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)


def username_exists(username):
    return username.lower() in load_users()


def create_user(username, password):
    users = load_users()
    users[username.lower()] = {
        "username": username,
        "password_hash": generate_password_hash(password),
    }
    save_users(users)