import re

from auth import services

USERNAME_PATTERN = re.compile(r"[A-Za-z0-9]{4,20}")
PASSWORD_PATTERN = re.compile(r"[\x21-\x7E]{8,64}")


def validate_username(username):
    """Возвращает текст ошибки или None, если всё в порядке."""
    if not USERNAME_PATTERN.fullmatch(username):
        return "Username must be 4-20 characters: Latin letters and digits only"
    if services.username_exists(username):
        return "This username is already taken"
    return None


def validate_password(password):
    if not PASSWORD_PATTERN.fullmatch(password):
        return "Password must be 8-64 characters: Latin letters, digits and symbols, no spaces"
    return None


def validate_signup(username, password):
    """Возвращает список ошибок. Пустой список значит, что данные корректны."""
    errors = []
    for error in (validate_username(username), validate_password(password)):
        if error:
            errors.append(error)
    return errors