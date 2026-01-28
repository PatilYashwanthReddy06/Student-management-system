import os
from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_db_connection
from dotenv import load_dotenv

# Load environment variables early
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")


def query_all(query: str, params=None):
    """Run a SELECT query and return rows as dictionaries."""
    params = params or ()
    with get_db_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params)
        return cursor.fetchall()


def execute(query: str, params=None):
    """Run INSERT/UPDATE/DELETE queries."""
    params = params or ()
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()


@app.route("/")
def home():
    stats = {
        "student_count": query_all("SELECT COUNT(*) AS count FROM students")[0]["count"],
        "course_count": query_all("SELECT COUNT(*) AS count FROM courses")[0]["count"],
        "enrollment_count": query_all("SELECT COUNT(*) AS count FROM enrollments")[0]["count"],
    }
    return render_template("index.html", stats=stats)


# ---------------- Students ---------------- #
@app.route("/students")
def list_students():
    students = query_all("SELECT * FROM students ORDER BY created_at DESC")
    return render_template("students.html", students=students)


@app.route("/students", methods=["POST"])
def create_student():
    name = request.form.get("name")
    email = request.form.get("email")
    major = request.form.get("major")

    if not name or not email:
        flash("Name and email are required.", "error")
        return redirect(url_for("list_students"))

    try:
        execute(
            "INSERT INTO students (name, email, major) VALUES (%s, %s, %s)",
            (name, email, major),
        )
        flash("Student added!", "success")
    except Exception as err:
        flash(f"Could not add student: {err}", "error")
    return redirect(url_for("list_students"))


@app.route("/students/<int:student_id>/update", methods=["POST"])
def update_student(student_id):
    name = request.form.get("name")
    email = request.form.get("email")
    major = request.form.get("major")
    if not name or not email:
        flash("Name and email are required.", "error")
        return redirect(url_for("list_students"))

    try:
        execute(
            "UPDATE students SET name=%s, email=%s, major=%s WHERE id=%s",
            (name, email, major, student_id),
        )
        flash("Student updated!", "success")
    except Exception as err:
        flash(f"Could not update student: {err}", "error")
    return redirect(url_for("list_students"))


@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    try:
        execute("DELETE FROM students WHERE id=%s", (student_id,))
        flash("Student removed.", "success")
    except Exception as err:
        flash(f"Could not delete student: {err}", "error")
    return redirect(url_for("list_students"))


# ---------------- Courses ---------------- #
@app.route("/courses")
def list_courses():
    courses = query_all("SELECT * FROM courses ORDER BY created_at DESC")
    return render_template("courses.html", courses=courses)


@app.route("/courses", methods=["POST"])
def create_course():
    title = request.form.get("title")
    instructor = request.form.get("instructor")
    credits = request.form.get("credits") or 3

    if not title or not instructor:
        flash("Title and instructor are required.", "error")
        return redirect(url_for("list_courses"))

    try:
        execute(
            "INSERT INTO courses (title, instructor, credits) VALUES (%s, %s, %s)",
            (title, instructor, credits),
        )
        flash("Course added!", "success")
    except Exception as err:
        flash(f"Could not add course: {err}", "error")
    return redirect(url_for("list_courses"))


@app.route("/courses/<int:course_id>/update", methods=["POST"])
def update_course(course_id):
    title = request.form.get("title")
    instructor = request.form.get("instructor")
    credits = request.form.get("credits") or 3

    if not title or not instructor:
        flash("Title and instructor are required.", "error")
        return redirect(url_for("list_courses"))

    try:
        execute(
            "UPDATE courses SET title=%s, instructor=%s, credits=%s WHERE id=%s",
            (title, instructor, credits, course_id),
        )
        flash("Course updated!", "success")
    except Exception as err:
        flash(f"Could not update course: {err}", "error")
    return redirect(url_for("list_courses"))


@app.route("/courses/<int:course_id>/delete", methods=["POST"])
def delete_course(course_id):
    try:
        execute("DELETE FROM courses WHERE id=%s", (course_id,))
        flash("Course removed.", "success")
    except Exception as err:
        flash(f"Could not delete course: {err}", "error")
    return redirect(url_for("list_courses"))


# ---------------- Enrollments ---------------- #
@app.route("/enrollments")
def list_enrollments():
    enrollments = query_all(
        """
        SELECT e.id, s.name AS student, c.title AS course, e.grade, e.created_at
        FROM enrollments e
        JOIN students s ON e.student_id = s.id
        JOIN courses c ON e.course_id = c.id
        ORDER BY e.created_at DESC
        """
    )
    students = query_all("SELECT id, name FROM students ORDER BY name ASC")
    courses = query_all("SELECT id, title FROM courses ORDER BY title ASC")
    return render_template(
        "enrollments.html",
        enrollments=enrollments,
        students=students,
        courses=courses,
    )


@app.route("/enrollments", methods=["POST"])
def create_enrollment():
    student_id = request.form.get("student_id")
    course_id = request.form.get("course_id")
    grade = request.form.get("grade")

    if not student_id or not course_id:
        flash("Student and course are required.", "error")
        return redirect(url_for("list_enrollments"))

    try:
        execute(
            "INSERT INTO enrollments (student_id, course_id, grade) VALUES (%s, %s, %s)",
            (student_id, course_id, grade),
        )
        flash("Enrollment added!", "success")
    except Exception as err:
        flash(f"Could not add enrollment: {err}", "error")
    return redirect(url_for("list_enrollments"))


@app.route("/enrollments/<int:enrollment_id>/update", methods=["POST"])
def update_enrollment(enrollment_id):
    grade = request.form.get("grade")
    try:
        execute("UPDATE enrollments SET grade=%s WHERE id=%s", (grade, enrollment_id))
        flash("Enrollment updated!", "success")
    except Exception as err:
        flash(f"Could not update enrollment: {err}", "error")
    return redirect(url_for("list_enrollments"))


@app.route("/enrollments/<int:enrollment_id>/delete", methods=["POST"])
def delete_enrollment(enrollment_id):
    try:
        execute("DELETE FROM enrollments WHERE id=%s", (enrollment_id,))
        flash("Enrollment removed.", "success")
    except Exception as err:
        flash(f"Could not delete enrollment: {err}", "error")
    return redirect(url_for("list_enrollments"))


if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
