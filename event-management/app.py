from flask import Flask
from extensions import db, login_manager


from routes.events import events_bp
from routes.reports import reports_bp
from routes.register import register_bp
from routes.feedback import feedback_bp
from routes.admin import admin_bp
from routes.student import student_bp

app = Flask(__name__)
app.secret_key = "supersecretkey"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'admin.login'
login_manager.login_message = 'Please log in to access this page.'

@login_manager.user_loader
def load_user(user_id):
    from models import Admin, Student
    # Try to find user in Admin table first, then Student table
    admin = Admin.query.get(int(user_id))
    if admin:
        return admin
    return Student.query.get(int(user_id))

# Create database tables
with app.app_context():
    db.create_all()
    
    # Create default admin user if none exists
    from models import Admin
    if not Admin.query.first():
        admin = Admin(
            username='admin',
            email='admin@educare.com'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Default admin created: username='admin', password='admin123'")




app.register_blueprint(events_bp, url_prefix="/events")
app.register_blueprint(reports_bp, url_prefix="/reports")
app.register_blueprint(register_bp, url_prefix="/register")
app.register_blueprint(feedback_bp, url_prefix="/feedback")
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(student_bp, url_prefix="/student")


from flask import redirect, url_for, render_template


@app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
