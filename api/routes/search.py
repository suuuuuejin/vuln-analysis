from flask import Blueprint, request, jsonify
from services.search_service import run_search

search_bp = Blueprint('search', __name__)

@search_bp.route('', methods=['GET'])
def search():
    return jsonify(run_search(request.args.get('q', ''), request.args.get('sort', 'id')))
