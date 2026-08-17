from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_db_connection():
    connection = sqlite3.connect("internships.db")
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS internships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            application_date TEXT,
            job_link TEXT
        )
    """)

    connection.commit()
    connection.close()


@app.route("/")
def home():

    connection = get_db_connection()

    all_internships = connection.execute(
        "SELECT * FROM internships ORDER BY id DESC"
    ).fetchall()

    # Analytics
    total = len(all_internships)

    applied = sum(
        1 for internship in all_internships
        if internship["status"] == "Applied"
    )

    interviews = sum(
        1 for internship in all_internships
        if internship["status"] == "Interview"
    )

    selected = sum(
        1 for internship in all_internships
        if internship["status"] == "Selected"
    )

    rejected = sum(
        1 for internship in all_internships
        if internship["status"] == "Rejected"
    )

    interview_rate = round(
        (interviews / total) * 100, 1
    ) if total else 0

    selection_rate = round(
        (selected / total) * 100, 1
    ) if total else 0

    # Search and filter
    search = request.args.get("search", "")
    status = request.args.get("status", "")

    internships = all_internships

    if search:
        internships = [
            internship for internship in internships
            if search.lower() in internship["company"].lower()
            or search.lower() in internship["role"].lower()
        ]

    if status:
        internships = [
            internship for internship in internships
            if internship["status"] == status
        ]

    connection.close()

    return render_template(
        "index.html",
        internships=internships,
        all_internships=all_internships,
        search=search,
        selected_status=status,
        total=total,
        applied=applied,
        interviews=interviews,
        selected=selected,
        rejected=rejected,
        interview_rate=interview_rate,
        selection_rate=selection_rate
    )

@app.route("/edit/<int:internship_id>")
def edit_internship(internship_id):

    connection = get_db_connection()

    internship = connection.execute(
        "SELECT * FROM internships WHERE id = ?",
        (internship_id,)
    ).fetchone()

    connection.close()

    return render_template(
        "edit.html",
        internship=internship
    )


@app.route("/update/<int:internship_id>", methods=["POST"])
def update_internship(internship_id):

    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]
    application_date = request.form["application_date"]
    job_link = request.form["job_link"]

    connection = get_db_connection()

    connection.execute("""
        UPDATE internships
        SET company = ?,
            role = ?,
            status = ?,
            application_date = ?,
            job_link = ?
        WHERE id = ?
    """, (
        company,
        role,
        status,
        application_date,
        job_link,
        internship_id
    ))

    connection.commit()
    connection.close()

    return redirect("/")

@app.route("/delete/<int:internship_id>", methods=["POST"])
def delete_internship(internship_id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM internships WHERE id = ?",
        (internship_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")

@app.route("/add", methods=["POST"])
def add_internship():

    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]
    application_date = request.form["application_date"]
    job_link = request.form["job_link"]

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO internships
        (company, role, status, application_date, job_link)
        VALUES (?, ?, ?, ?, ?)
    """, (
        company,
        role,
        status,
        application_date,
        job_link
    ))

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    create_table()
    app.run(debug=True)