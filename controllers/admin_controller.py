from flask import Blueprint, render_template

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/dashboard")
def admin_dashboard():
    return render_template("admin/admin_dashboard.html")


@admin_bp.route("/admin/users")
def manage_users():
    return render_template("admin/manage_users.html")


@admin_bp.route("/admin/reports")
def reports():
    return render_template("admin/reports.html")
