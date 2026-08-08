# Flask Login & Registration System

A backend-first authentication web application built with **Flask**, **Flask-SQLAlchemy**, and **SQLite**.

The application provides user registration, login, logout, session-based authentication, server-side validation, secure password hashing, and a protected dashboard with a responsive frontend.

## Features

- User registration
- Unique email validation
- Server-side input validation
- Password confirmation
- Minimum 8-character password requirement
- Secure password hashing using Werkzeug
- User authentication
- Session-based login state
- Protected dashboard
- Logout functionality
- SQLite database with SQLAlchemy ORM
- Responsive and minimal user interface
- Password show/hide functionality

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming language |
| Flask | Web framework |
| Flask-SQLAlchemy | Database ORM |
| SQLite | Database |
| SQLAlchemy | Database interaction |
| Werkzeug | Password hashing |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Password visibility interaction |

## Project Structure

```text
12-fsd-flask/
│
├── app.py
├── README.md
├── requirements.txt
│
├── static/
│   ├── script.js
│   └── style.css
│
└── templates/
    ├── base.html
    ├── register.html
    ├── login.html
    └── dashboard.html
```

The SQLite database is created locally inside the `instance/` directory. The database and virtual environment are excluded from Git using `.gitignore`.

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/yedukrishna012/12-fsd-flask.git
cd 12-fsd-flask
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask application

```bash
python3 app.py
```

Open the application in a browser:

```text
http://127.0.0.1:5000
```

---

## Application Routes

| Method | Route | Description |
|---|---|---|
| `GET` | `/register` | Displays the registration form |
| `POST` | `/register` | Validates and creates a new user |
| `GET` | `/login` | Displays the login form |
| `POST` | `/login` | Validates credentials and creates a session |
| `GET` | `/dashboard` | Displays the protected dashboard |
| `GET` | `/logout` | Clears the session and logs the user out |

---

## Registration Validation

The registration endpoint performs server-side validation before creating a user.

The following rules are enforced:

- Email is required.
- Password is required.
- Confirm password is required.
- Password must contain at least 8 characters.
- Password and confirmation must match.
- Email addresses must be unique.

If validation fails, the user is shown an appropriate error message and the account is not created.

---

## Login Validation

The login endpoint validates the submitted credentials against the database.

The following checks are performed:

- Email is required.
- Password is required.
- The email must exist in the database.
- The supplied password must match the stored password hash.

A valid login creates a Flask session containing the user's email and redirects the user to the protected dashboard.

---

## GET vs POST

### GET

GET requests are used to retrieve or display information.

For example:

```text
GET /login
```

displays the login form.

Similarly:

```text
GET /register
```

displays the registration form.

### POST

POST requests are used to submit data to the server.

For example:

```text
POST /login
```

submits the user's login credentials for authentication.

POST is preferred for credentials because sensitive form data should not be placed in the URL. URLs can be stored in browser history, server logs, analytics systems, and other locations.

However, using POST by itself does not make credential transmission secure. A production application must also use **HTTPS/TLS**.

---

## Why Client-Side Validation Is Not Security

Client-side validation improves the user experience by providing immediate feedback before a form is submitted.

For example, HTML attributes such as:

```html
required
```

and:

```html
minlength="8"
```

can help prevent invalid input through the normal webpage.

However, client-side validation cannot be trusted as a security mechanism.

A user can:

- Disable JavaScript.
- Modify the webpage.
- Change HTML validation rules.
- Send HTTP requests directly to the Flask server.

Therefore, this application performs validation on the **server side** as well.

The Flask backend independently validates registration and login data before processing it.

---

## Password Hashing

Passwords must never be stored as plaintext.

If plaintext passwords were stored in the database and the database were compromised, an attacker could immediately obtain the users' original passwords.

This application uses Werkzeug's password hashing functions.

During registration:

```python
generate_password_hash()
```

is used to create a password hash before the password is stored.

During login:

```python
check_password_hash()
```

is used to verify the supplied password against the stored hash.

The database therefore stores:

```text
password_hash
```

instead of the user's original password.

Password hashing provides an important layer of protection if the database is exposed.

---

## Sessions

A session allows the Flask application to remember that a user has successfully logged in across multiple requests.

After successful authentication, the application stores the user's email in the Flask session:

```python
session["user_email"] = user.email
```

The protected `/dashboard` route checks whether the session contains the user's email.

If the user is not logged in:

```text
/dashboard
      ↓
   /login
```

the application redirects them to the login page.

When the user logs out, the session is cleared:

```python
session.clear()
```

This removes the stored authentication information and logs the user out.

---

## Database

The application uses **SQLite** through **Flask-SQLAlchemy**.

The `User` model contains the required fields:

| Column | Description |
|---|---|
| `id` | Primary key |
| `email` | User email address; unique |
| `password_hash` | Hashed password |

The database is automatically created when the application initializes the database.

No plaintext passwords are stored.

---

## Authentication Flow

The application follows this basic authentication flow:

```text
                 ┌──────────────┐
                 │   Register   │
                 └──────┬───────┘
                        │
                        ▼
              Server-side validation
                        │
                        ▼
               Password hashing
                        │
                        ▼
                  SQLite DB
                        │
                        ▼
                     Login
                        │
                        ▼
              Verify password hash
                        │
                        ▼
                 Create session
                        │
                        ▼
                  Dashboard
                        │
                        ▼
                    Logout
                        │
                        ▼
                Clear session
                        │
                        ▼
                     Login
```

---

## Testing

The following application flows were tested:

- Registering a new user
- Required-field validation
- Password length validation
- Password confirmation validation
- Duplicate email prevention
- Successful login
- Invalid login credentials
- Protected dashboard access
- Direct `/dashboard` access while logged out
- Logout functionality
- Password hash storage in SQLite
- Password show/hide functionality

### Protected Route Test

When logged out, directly accessing:

```text
http://127.0.0.1:5000/dashboard
```

redirects the user to:

```text
http://127.0.0.1:5000/login
```

This confirms that the dashboard is protected by session-based authentication.

---

## Security Considerations

This project demonstrates fundamental authentication concepts, including:

- Server-side validation
- Password hashing
- Session-based authentication
- Unique user identification
- Protected routes

For a production application, additional security measures would be required, such as:

- HTTPS/TLS
- Secure environment-based secret keys
- CSRF protection
- Rate limiting
- Secure cookie configuration
- Account lockout or throttling
- Email verification
- Password reset functionality

These features are outside the scope of this assignment.

---

## Submission Status

- [x] Flask application created
- [x] Virtual environment configured
- [x] Flask and Flask-SQLAlchemy installed
- [x] SQLite database implemented
- [x] SQLAlchemy User model implemented
- [x] Registration implemented
- [x] Login implemented
- [x] Logout implemented
- [x] Session-based authentication implemented
- [x] Protected dashboard implemented
- [x] Server-side validation implemented
- [x] Password hashing implemented
- [x] HTML templates created
- [x] CSS styling added
- [x] JavaScript password visibility toggle added
- [x] Application tested
- [x] README documentation completed
- [x] Git repository initialized
- [x] Project pushed to GitHub

## Repository

**Repository Name:** `12-fsd-flask`

**GitHub:** https://github.com/yedukrishna012/12-fsd-flask
