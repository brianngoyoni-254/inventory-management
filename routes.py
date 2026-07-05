from flask import Blueprint, jsonify
from inventory import inventory

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.route("/")
def home():
    return jsonify({
        "message": "Inventory API is running."
    })


@inventory_bp.route("/inventory", methods=["GET"])
def get_inventory():
    """
    Return all inventory items.
    """
    return jsonify(inventory), 200