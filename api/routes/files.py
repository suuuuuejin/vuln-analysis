from flask import Blueprint, request, jsonify
from services.file_service import fetch_file, upload_avatar

files_bp = Blueprint('files', __name__)

@files_bp.route('/fetch', methods=['GET'])
def fetch():
    return jsonify(fetch_file(request.args.get('path', '')))

@files_bp.route('/avatar', methods=['POST'])
def avatar():
    return jsonify(upload_avatar(request.json or {}))
