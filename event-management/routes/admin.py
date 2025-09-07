from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models import Admin, Event, Student, Registration, Attendance, Feedback

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        
        admin = Admin.query.filter_by(username=username).first()
        
        if admin and admin.check_password(password):
            login_user(admin)
            flash('Login successful!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template("admin/login.html")

@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin.login'))

@admin_bp.route("/dashboard")
@login_required
def dashboard():
    # Get statistics
    total_events = Event.query.count()
    total_students = Student.query.count()
    total_registrations = Registration.query.count()
    total_feedback = Feedback.query.count()
    
    # Get recent events
    recent_events = Event.query.order_by(Event.id.desc()).limit(5).all()
    
    # Get recent registrations
    recent_registrations = Registration.query.order_by(Registration.id.desc()).limit(5).all()
    
    return render_template("admin/dashboard.html", 
                         total_events=total_events,
                         total_students=total_students,
                         total_registrations=total_registrations,
                         total_feedback=total_feedback,
                         recent_events=recent_events,
                         recent_registrations=recent_registrations)

@admin_bp.route("/events")
@login_required
def events():
    events = Event.query.all()
    return render_template("admin/events.html", events=events)

@admin_bp.route("/students")
@login_required
def students():
    students = Student.query.all()
    return render_template("admin/students.html", students=students)

@admin_bp.route("/reports")
@login_required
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

    return render_template("admin/reports.html", 
                         event_popularity=event_popularity, 
                         student_participation=student_participation)

@admin_bp.route("/attendance", methods=["GET", "POST"])
@login_required
def attendance():
    if request.method == "POST":
        event_id = request.form["event_id"]
        registrations = Registration.query.filter_by(event_id=event_id).all()
        
        for reg in registrations:
            status = request.form.get(f"status_{reg.student.id}")
            if status:
                attendance = Attendance.query.filter_by(student_id=reg.student.id, event_id=event_id).first()
                if attendance:
                    attendance.status = status
                else:
                    attendance = Attendance(student_id=reg.student.id, event_id=event_id, status=status)
                    db.session.add(attendance)
        
        db.session.commit()
        flash('Attendance marked successfully!', 'success')
        return redirect(url_for('admin.attendance'))
    
    events = Event.query.all()
    return render_template("admin/attendance.html", events=events)

@admin_bp.route("/attendance/<int:event_id>")
@login_required
def attendance_for_event(event_id):
    event = Event.query.get_or_404(event_id)
    registrations = Registration.query.filter_by(event_id=event_id).all()
    
    # Get existing attendance records
    attendance_records = {}
    for reg in registrations:
        attendance = Attendance.query.filter_by(student_id=reg.student.id, event_id=event_id).first()
        attendance_records[reg.student.id] = attendance.status if attendance else None
    
    return render_template("admin/attendance_form.html", 
                         event=event, 
                         registrations=registrations, 
                         attendance_records=attendance_records)
