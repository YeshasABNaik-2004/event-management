from flask import Blueprint, render_template, request, redirect, url_for
from models import Event, Student, Registration, Attendance, Feedback

events_bp = Blueprint("events", __name__)

@events_bp.route("/reports")
def reports():
    # Get event popularity
    events = Event.query.all()
    event_popularity = []
    for event in events:
        count = len(event.registrations)
        event_popularity.append({"title": event.title, "count": count})
    event_popularity.sort(key=lambda x: x["count"], reverse=True)

    # Get student participation
    students = Student.query.all()
    student_participation = []
    for student in students:
        count = len(student.registrations)
        student_participation.append({"name": student.name, "email": student.email, "count": count})
    student_participation.sort(key=lambda x: x["count"], reverse=True)

    return render_template("reports.html", event_popularity=event_popularity, student_participation=student_participation)

from flask import Blueprint, render_template, request, redirect, url_for
from models import Event, Student, Registration, Attendance, Feedback

events_bp = Blueprint("events", __name__)

@events_bp.route("/reports/event-popularity")
def event_popularity():
    events = Event.query.all()
    report = []
    for event in events:
        count = len(event.registrations)
        report.append({"title": event.title, "count": count})
    report.sort(key=lambda x: x["count"], reverse=True)
    return {"event_popularity": report}

@events_bp.route("/reports/student-participation")
def student_participation():
    students = Student.query.all()
    report = []
    for student in students:
        count = len(student.registrations)
        report.append({"name": student.name, "email": student.email, "count": count})
    report.sort(key=lambda x: x["count"], reverse=True)
    return {"student_participation": report}

@events_bp.route("/feedback", methods=["POST"])
def feedback():
    event_id = request.form["event_id"]
    email = request.form["email"]
    rating = int(request.form["rating"])
    comment = request.form["comment"]
    from extensions import db
    student = Student.query.filter_by(email=email).first()
    if not student:
        return redirect(url_for("events.events"))  # Only registered students can submit feedback
    feedback = Feedback.query.filter_by(student_id=student.id, event_id=event_id).first()
    if feedback:
        feedback.rating = rating
        feedback.comment = comment
    else:
        feedback = Feedback(student_id=student.id, event_id=event_id, rating=rating, comment=comment)
        db.session.add(feedback)
    db.session.commit()
    return redirect(url_for("events.events"))

@events_bp.route("/attendance", methods=["POST"])
def attendance():
    event_id = request.form["event_id"]
    from extensions import db
    registrations = Registration.query.filter_by(event_id=event_id).all()
    for reg in registrations:
        status = request.form.get(f"status_{reg.student.id}")
        attendance = Attendance.query.filter_by(student_id=reg.student.id, event_id=event_id).first()
        if attendance:
            attendance.status = status
        else:
            attendance = Attendance(student_id=reg.student.id, event_id=event_id, status=status)
            db.session.add(attendance)
    db.session.commit()
    return redirect(url_for("events.events"))

@events_bp.route("/events", methods=["GET"])
def events():
    events = Event.query.all()
    return render_template("events.html", events=events)

@events_bp.route("/events/add", methods=["POST"])
def add_event():
    title = request.form["title"]
    description = request.form["description"]
    date = request.form["date"]
    event_type = request.form["event_type"]
    new_event = Event(title=title, description=description, date=date, event_type=event_type)
    from extensions import db
    db.session.add(new_event)
    db.session.commit()
    return redirect(url_for("events.events"))


@events_bp.route("/register", methods=["POST"])
def register():
    event_id = request.form["event_id"]
    name = request.form["name"]
    email = request.form["email"]
    from extensions import db
    student = Student.query.filter_by(email=email).first()
    if not student:
        student = Student(name=name, email=email)
        db.session.add(student)
        db.session.commit()
    # Prevent duplicate registration
    existing = Registration.query.filter_by(student_id=student.id, event_id=event_id).first()
    if not existing:
        registration = Registration(student_id=student.id, event_id=event_id)
        db.session.add(registration)
        db.session.commit()
    return redirect(url_for("events.events"))
