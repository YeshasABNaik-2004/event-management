from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models import Student, Event, Registration, Attendance, Feedback

student_bp = Blueprint("student", __name__)

@student_bp.route("/login", methods=["GET", "POST"])
def login():
    """Student login page"""
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        
        student = Student.query.filter_by(email=email).first()
        
        if student and student.check_password(password):
            login_user(student)
            flash('Login successful!', 'success')
            return redirect(url_for('student.dashboard'))
        else:
            flash('Invalid email or password!', 'error')
    
    return render_template("student/login.html")

@student_bp.route("/logout")
@login_required
def logout():
    """Student logout"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('student.login'))

@student_bp.route("/register-account", methods=["GET", "POST"])
def register_account():
    """Student account registration"""
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template("student/register_account.html")
        
        # Check if student already exists
        existing_student = Student.query.filter_by(email=email).first()
        if existing_student:
            flash('An account with this email already exists!', 'error')
            return render_template("student/register_account.html")
        
        # Create new student account
        student = Student(name=name, email=email)
        student.set_password(password)
        db.session.add(student)
        db.session.commit()
        
        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('student.login'))
    
    return render_template("student/register_account.html")

@student_bp.route("/")
@login_required
def dashboard():
    """Student dashboard showing available events and their registrations"""
    events = Event.query.all()
    return render_template("student/dashboard.html", events=events)

@student_bp.route("/register", methods=["GET", "POST"])
@login_required
def register():
    """Student registration for events"""
    if request.method == "POST":
        event_id = request.form["event_id"]

        # Check if already registered for this event
        existing_registration = Registration.query.filter_by(
            student_id=current_user.id, 
            event_id=event_id
        ).first()
        
        if existing_registration:
            flash('You are already registered for this event!', 'warning')
        else:
            # Register student for event
            registration = Registration(student_id=current_user.id, event_id=event_id)
            db.session.add(registration)
            db.session.commit()
            flash('Successfully registered for the event!', 'success')

        return redirect(url_for('student.dashboard'))

    events = Event.query.all()
    return render_template("student/register.html", events=events)

@student_bp.route("/my-events")
@login_required
def my_events():
    """Show student's registered events"""
    registrations = Registration.query.filter_by(student_id=current_user.id).all()
    return render_template("student/my_events.html", registrations=registrations, student=current_user)

@student_bp.route("/feedback", methods=["GET", "POST"])
@login_required
def feedback():
    """Student feedback submission"""
    if request.method == "POST":
        event_id = request.form["event_id"]
        rating = int(request.form["rating"])
        comment = request.form.get("comment", "")
        
        # Check if student is registered for this event
        registration = Registration.query.filter_by(
            student_id=current_user.id, 
            event_id=event_id
        ).first()
        
        if not registration:
            flash('You must be registered for this event to submit feedback.', 'error')
            return redirect(url_for('student.feedback'))
        
        # Check if feedback already exists
        existing_feedback = Feedback.query.filter_by(
            student_id=current_user.id, 
            event_id=event_id
        ).first()
        
        if existing_feedback:
            existing_feedback.rating = rating
            existing_feedback.comment = comment
            flash('Feedback updated successfully!', 'success')
        else:
            feedback = Feedback(
                student_id=current_user.id, 
                event_id=event_id, 
                rating=rating, 
                comment=comment
            )
            db.session.add(feedback)
            flash('Feedback submitted successfully!', 'success')
        
        db.session.commit()
        return redirect(url_for('student.feedback'))
    
    events = Event.query.all()
    return render_template("student/feedback.html", events=events)
