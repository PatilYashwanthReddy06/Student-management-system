# Student Management System (Flask + MySQL)

Beginner-friendly CRUD web app to manage students, courses, and enrollments. Built with Flask, MySQL, and a small amount of HTML/CSS/JS. Good for CSE resume projects or demos.

## Features
- Add, edit, delete students and courses.
- Enroll students into courses and record grades.
- Clean UI, flash messages, and simple validation.

## Quickstart
1) Install Python 3.10+ and MySQL.
2) Clone/download this folder and open a terminal in it.
3) Create a virtual environment (recommended):
```
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```
4) Install dependencies:
```
pip install -r requirements.txt
```
5) Set environment variables (copy `sample.env` to `.env` and edit):
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_mgmt
SECRET_KEY=change-me
```
6) Create the database and tables:
```
mysql -u root -p < schema.sql
```
7) Run the app:
```
python app.py
# open http://localhost:5000
```

## Project Structure
- `app.py` — Flask routes + basic CRUD logic.
- `db.py` — MySQL connection helper and optional initializer.
- `templates/` — HTML pages with Jinja2 templating.
- `static/` — CSS and small JS helper.
- `schema.sql` — Database schema (students, courses, enrollments).
- `sample.env` — Example environment variables.

## Notes for Students
- The code is intentionally straightforward (no ORMs or heavy patterns).
- Add features: search, pagination, auth, CSV export, or REST API endpoints.
- When deploying, set a strong `SECRET_KEY` and disable `debug`.
