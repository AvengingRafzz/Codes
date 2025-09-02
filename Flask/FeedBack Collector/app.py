# Import necessary libraries
from datetime import datetime, timezone
from flask import Flask, render_template, request, redirect, flash, session, url_for
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user, login_required
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)
app.config["SECRET_KEY"] = "a11b3ded95072a4fde4addf728607712"  # Secret key for session and flash
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///feedback.db"  # SQLite DB
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # Disable modification tracking for performance
db = SQLAlchemy(app)  # Initialize SQLAlchemy for database

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)  # Bind login manager to app
login_manager.login_view = "login"  # If not logged in, user is redirected to this route # type:ignore

# Initialize Bcrypt
bcrypt = Bcrypt(app)

# Define User model for authentication
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)  # Unique user ID
    username = db.Column(db.String(200), unique=True, nullable=False)  # Username
    email = db.Column(db.String(200), unique=True, nullable=False)  # Email
    password = db.Column(db.String(200), nullable=False)  # Password (should be hashed in production!)

    def __repr__(self) -> str:
        return f"{self.username} - {self.email}"

# Load user function for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))  # Retrieve user object using ID

# Signup route: allows new users to register
@app.route('/signup', methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        if not username or not email or not password:
            flash("Please fill all the fields", "error")  # Flash error if fields are empty
        else:
            # hashing passwords through Bcrypt 
            hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            
            # Create and store new user in DB
            user = User(username=username, email=email, password=hashed_password)  # Password should be hashed! #type: ignore
            db.session.add(user)
            db.session.commit()
            flash("Signup Successful. Please log in.", "success")
            return redirect(url_for("login"))  # Redirect to login page after signup

    return render_template("signup.html")  # Display signup form

# Login route: authenticates user
@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(username=request.form["username"]).first()
        password = request.form["password"]
 
        if not user:
            flash("User not found.", "error")
        else:
            if bcrypt.check_password_hash(user.password, password):  # In production, use password hashing
                login_user(user)  # Log the user in
                flash("Successful Login", "success")
                return redirect(url_for('createFB'))  # Redirect to protected route
            else:
                flash("Incorrect Password", "error")
        
    return render_template("login.html")  # Display login form

# Logout route: logs user out
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Successful Logout", "success")
    return redirect(url_for('login'))  # Redirect to login page

# Feedback model: stores feedback entries
class Feedback(db.Model):
    sno = db.Column(db.Integer, primary_key=True)  # Serial number
    name = db.Column(db.String(200), nullable=False)  # Name
    email = db.Column(db.String(200), nullable=False)  # Email
    comm = db.Column(db.String(500), nullable=False)  # Feedback message
    date_created = db.Column(db.DateTime, default=datetime.now(timezone.utc))  # Timestamp

    def __repr__(self) -> str:
        return f"{self.sno} - {self.name}"

# Protected route: only logged-in users can access this route
@app.route('/', methods=["GET", "POST"])
@login_required
def createFB():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        comm = request.form["comm"]

        if not name or not email or not comm:
            flash("Please fill all the fields", "error")
        else:
            # Store feedback entry in DB
            entry = Feedback(name=name, email=email, comm=comm) #type: ignore
            db.session.add(entry)
            db.session.commit()
            flash("Feedback submitted successfully!", "success")
        return redirect(url_for('createFB'))

    return render_template('index.html')  # Show feedback form

# View all feedback entries
@app.route('/feedback')
@login_required
def readFB():
    allFeedback = Feedback.query.all()  # Retrieve all feedback entries
    return render_template('feedback.html', allFeedback=allFeedback)

# Delete specific feedback entry
@app.route('/delete/<int:sno>')
@login_required
def deleteFB(sno):
    feedback = Feedback.query.filter_by(sno=sno).first()  # Find feedback by serial number
    db.session.delete(feedback)  # Delete entry from DB
    db.session.commit()
    return redirect("/feedback")

# Handle 404 (page not found) errors
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

# Handle 500 (server error) errors
@app.errorhandler(500)
def internal_error(e):
    return render_template("500.html"), 500

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
