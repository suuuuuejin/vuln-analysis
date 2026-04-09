from flask import Blueprint, request, jsonify
from services.auth_service import login_user, reset_password

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    return jsonify(login_user(request.json or {}))

@auth_bp.route('/reset', methods=['POST'])
def reset():
    return jsonify(reset_password(request.json or {}))
