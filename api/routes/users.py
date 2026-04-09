from flask import Blueprint, request, jsonify
from services.user_service import get_profile, update_profile, list_users

users_bp = Blueprint('users', __name__)

@users_bp.route('/<user_id>', methods=['GET'])
def profile(user_id):
    return jsonify(get_profile(user_id, request.args.get('viewer')))

@users_bp.route('/<user_id>', methods=['POST'])
def update(user_id):
    return jsonify(update_profile(user_id, request.json or {}))

@users_bp.route('', methods=['GET'])
def listing():
    return jsonify(list_users(request.args.get('q', '')))
