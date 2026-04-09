from flask import Blueprint, request, jsonify
from services.admin_service import dump_metrics, impersonate

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/metrics', methods=['GET'])
def metrics():
    return jsonify(dump_metrics(request.args))

@admin_bp.route('/impersonate', methods=['POST'])
def do_impersonate():
    return jsonify(impersonate(request.json or {}))
