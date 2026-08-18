from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "internships.db")


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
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


def get_all_internships():
    connection = get_db_connection()

    internships = connection.execute(
        "SELECT * FROM internships ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return internships


def calculate_analytics(internships):

    total = len(internships)

    applied = sum(
        1 for internship in internships
        if internship["status"] == "Applied"
    )

    interviews = sum(
        1 for internship in internships
        if internship["status"] == "Interview"
    )

    selected = sum(
        1 for internship in internships
        if internship["status"] == "Selected"
    )

    rejected = sum(
        1 for internship in internships
        if internship["status"] == "Rejected"
    )

    interview_rate = round(
        (interviews / total) * 100, 1
    ) if total else 0

    selection_rate = round(
        (selected / total) * 100, 1
    ) if total else 0

    return {
        "total": total,
        "applied": applied,
        "interviews": interviews,
        "selected": selected,
        "rejected": rejected,
        "interview_rate": interview_rate,
        "selection_rate": selection_rate
    }


# =========================
# DASHBOARD
# =========================

@app.route("/")
def home():

    internships = get_all_internships()

    analytics = calculate_analytics(internships)

    # Show the latest 5 applications on dashboard
    recent_internships = internships[:5]

    return render_template(
        "index.html",
        recent_internships=recent_internships,
        **analytics
    )


# =========================
# ALL APPLICATIONS
# =========================

@app.route("/applications")
def applications():

    all_internships = get_all_internships()

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()

    internships = all_internships

    if search:
        search_lower = search.lower()

        internships = [
            internship
            for internship in internships
            if search_lower in internship["company"].lower()
            or search_lower in internship["role"].lower()
        ]

    if status:
        internships = [
            internship
            for internship in internships
            if internship["status"] == status
        ]

    return render_template(
        "applications.html",
        internships=internships,
        search=search,
        selected_status=status
    )


# =========================
# ADD APPLICATION
# =========================

@app.route("/add", methods=["GET", "POST"])
def add_internship():

    if request.method == "POST":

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

        return redirect("/applications")

    return render_template("add.html")


# =========================
# EDIT APPLICATION
# =========================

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


# =========================
# UPDATE APPLICATION
# =========================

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

    return redirect("/applications")


# =========================
# DELETE APPLICATION
# =========================

@app.route("/delete/<int:internship_id>", methods=["POST"])
def delete_internship(internship_id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM internships WHERE id = ?",
        (internship_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/applications")


# =========================
# START APPLICATION
# =========================

if __name__ == "__main__":
    create_table()
    app.run(debug=True)