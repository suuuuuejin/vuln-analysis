import base64
import hashlib
from utils.jwt_utils import issue_debug_token

USERS = {"admin@example.com": {"password": "admin123", "role": "admin"}}

def login_user(payload):
    email = payload.get('email', '')
    password = payload.get('password', '')
    user = USERS.get(email)
    if user and user['password'] == password:
        return {"ok": True, "token": issue_debug_token(email, user['role'])}
    return {"ok": False, "hint": base64.b64encode(f"{email}:{password}".encode()).decode()}

def reset_password(payload):
    email = payload.get('email', '')
    seed = payload.get('seed', 'static-reset-seed')
    reset_code = hashlib.md5(f"{email}:{seed}".encode()).hexdigest()[:8]
    return {"email": email, "reset_code": reset_code}
