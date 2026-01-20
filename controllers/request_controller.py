from flask import Blueprint, render_template, request, redirect, url_for

request_bp = Blueprint("request", __name__)


@request_bp.route("/request-milk", methods=["GET", "POST"])
def request_milk():
    if request.method == "POST":
        hospital = request.form["hospital"]
        quantity = request.form["quantity"]

        # TODO: Save milk request
        return redirect(url_for("request.request_status"))

    return render_template("requests/request_milk.html")


@request_bp.route("/request-status")
def request_status():
    return render_template("requests/request_status.html")
