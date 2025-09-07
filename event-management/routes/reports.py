
from flask import Blueprint, render_template, request
from models import Event, Registration, Attendance, Student, Feedback

reports_bp = Blueprint("reports", __name__)



@reports_bp.route("/", methods=["GET"])
def reports():
    event_type = request.args.get("event_type") if "event_type" in request.args else None
    if event_type:
        events = Event.query.filter_by(event_type=event_type).all()
    else:
        events = Event.query.all()

    # Registrations Per Event
    registrations = [(event.title, Registration.query.filter_by(event_id=event.id).count()) for event in events]

    # Attendance Percentage
    attendance = []
    for event in events:
        total_attendance = Attendance.query.filter_by(event_id=event.id).count()
        present_attendance = Attendance.query.filter_by(event_id=event.id, status="Present").count()
        percent = round(100.0 * present_attendance / total_attendance, 2) if total_attendance > 0 else 0.0
        attendance.append((event.title, percent))

    # Event Popularity Report
    event_popularity = sorted(
        [(event.title, Registration.query.filter_by(event_id=event.id).count()) for event in events],
        key=lambda x: x[1], reverse=True
    )

    # Student Participation Report
    students = Student.query.all()
    student_participation = []
    for student in students:
        reg_count = Registration.query.filter_by(student_id=student.id).count()
        student_participation.append((student.name, student.email, reg_count))

    # Top 3 Most Active Students (by events attended)
    student_attendance = []
    for student in students:
        attended = Attendance.query.filter_by(student_id=student.id, status="Present").count()
        student_attendance.append((student.name, student.email, attended))
    top_students = sorted(student_attendance, key=lambda x: x[2], reverse=True)[:3]

    # Event Feedback Summary
    feedback_summary = []
    for event in events:
        feedbacks = Feedback.query.filter_by(event_id=event.id).all()
        if feedbacks:
            avg_rating = round(sum(f.rating for f in feedbacks) / len(feedbacks), 2)
        else:
            avg_rating = None
        feedback_summary.append((event.title, avg_rating))

    return render_template(
        "reports.html",
        registrations=registrations,
        attendance=attendance,
        event_popularity=event_popularity,
        student_participation=student_participation,
        top_students=top_students,
        feedback_summary=feedback_summary,
        event_type=event_type
    )
