from flask import Blueprint, request, jsonify
from services.billing_service import preview_invoice

billing_bp = Blueprint('billing', __name__)

@billing_bp.route('/preview', methods=['POST'])
def preview():
    return jsonify(preview_invoice(request.json or {}))
