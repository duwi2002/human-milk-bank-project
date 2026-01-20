from flask import Blueprint, render_template

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.route("/inventory")
def inventory_dashboard():
    return render_template("inventory/inventory_dashboard.html")


@inventory_bp.route("/inventory/batches")
def milk_batches():
    return render_template("inventory/milk_batches.html")
