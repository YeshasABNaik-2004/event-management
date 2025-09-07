from flask import Blueprint, render_template

feedback_bp = Blueprint("feedback", __name__)

@feedback_bp.route("/")
def feedback_page():
    return render_template("feedback.html")
