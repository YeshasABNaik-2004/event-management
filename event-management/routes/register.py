from flask import Blueprint, request, render_template, redirect
from extensions import db
from models import Student, Event, Registration

register_bp = Blueprint("register", __name__)

@register_bp.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        event_id = request.form["event_id"]

        # Insert student if not exists
        student = Student.query.filter_by(email=email).first()
        if not student:
            student = Student(name=name, email=email)
            db.session.add(student)
            db.session.commit()

        # Register student for event
        registration = Registration.query.filter_by(student_id=student.id, event_id=event_id).first()
        if not registration:
            registration = Registration(student_id=student.id, event_id=event_id)
            db.session.add(registration)
            db.session.commit()

        return redirect("/register")

    events = Event.query.all()
    return render_template("register.html", events=events)
    events = c.fetchall()
    conn.close()
    return render_template("register.html", events=events)
