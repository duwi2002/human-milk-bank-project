from flask import Blueprint, render_template, request, redirect, url_for

donor_bp = Blueprint("donor", __name__)


@donor_bp.route("/donor/dashboard")
def donor_dashboard():
    return render_template("donor/donor_dashboard.html")


@donor_bp.route("/donor/donate", methods=["GET", "POST"])
def donate_milk():
    if request.method == "POST":
        quantity = request.form["quantity"]
        date = request.form["date"]

        # TODO: Save donation details
        return redirect(url_for("donor.donation_history"))

    return render_template("donor/donate_milk.html")


@donor_bp.route("/donor/history")
def donation_history():
    return render_template("donor/donation_history.html")
