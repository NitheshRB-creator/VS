
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Connect to MySQL database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=__import__("os").environ.get("MYSQL_PASSWORD", ""),
        database="EduHubDB"
    )


# Home page: Display student enrollments
@app.route("/")
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            e.EnrollmentID,
            CONCAT(s.FirstName, ' ', s.LastName) AS StudentName,
            c.CourseTitle,
            e.Status,
            e.ProgressPercentage
        FROM Enrollments e
        JOIN Students s ON e.StudentID = s.StudentID
        JOIN Courses c ON e.CourseID = c.CourseID
    """)

    enrollments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", enrollments=enrollments)


# Add a new course
@app.route("/add_course", methods=["POST"])
def add_course():
    title = request.form["title"]
    category = request.form["category"]
    price = request.form["price"]
    instructor_id = request.form["instructor_id"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Courses
        (CourseTitle, Category, Price, InstructorID)
        VALUES (%s, %s, %s, %s)
    """, (title, category, price, instructor_id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
