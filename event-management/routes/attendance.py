from flask import Blueprint, request, render_template, redirect
import sqlite3
from models import DB_NAME

attendance_bp = Blueprint("attendance", __name__)

@attendance_bp.route("/", methods=["GET", "POST"])
def attendance():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    if request.method == "POST":
        student_id = request.form["student_id"]
        event_id = request.form["event_id"]
        status = request.form["status"]

        c.execute("INSERT INTO attendance (student_id, event_id, status) VALUES (?, ?, ?)",
                  (student_id, event_id, status))
        conn.commit()
        conn.close()
        return redirect("/attendance/")

    conn.close()
    return render_template("attendance.html")
