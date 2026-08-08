from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

# Flask configuration
app.config["SECRET_KEY"] = "ictak-flask-login-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# User database model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


# Create the database and tables
with app.app_context():
    db.create_all()


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Server-side validation
        if not email:
            return render_template(
                "register.html",
                error="Email is required."
            )

        if not password:
            return render_template(
                "register.html",
                error="Password is required."
            )

        if not confirm_password:
            return render_template(
                "register.html",
                error="Please confirm your password."
            )

        if len(password) < 8:
            return render_template(
                "register.html",
                error="Password must be at least 8 characters."
            )

        if password != confirm_password:
            return render_template(
                "register.html",
                error="Passwords do not match."
            )

        # Check whether email already exists
        existing_user = db.session.execute(
            db.select(User).filter_by(email=email)
        ).scalar_one_or_none()

        if existing_user:
            return render_template(
                "register.html",
                error="An account with this email already exists."
            )

        # Hash password before storing it
        password_hash = generate_password_hash(password)

        new_user = User(
            email=email,
            password_hash=password_hash
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        # Server-side validation
        if not email:
            return render_template(
                "login.html",
                error="Email is required."
            )

        if not password:
            return render_template(
                "login.html",
                error="Password is required."
            )

        # Find user in database
        user = db.session.execute(
            db.select(User).filter_by(email=email)
        ).scalar_one_or_none()

        # Check credentials
        if user is None or not check_password_hash(
            user.password_hash,
            password
        ):
            return render_template(
                "login.html",
                error="Invalid email or password."
            )

        # Store logged-in user in session
        session["user_email"] = user.email

        return redirect(url_for("dashboard"))

    return render_template("login.html")


# Protected dashboard
@app.route("/dashboard")
def dashboard():
    if "user_email" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        email=session["user_email"]
    )


# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
