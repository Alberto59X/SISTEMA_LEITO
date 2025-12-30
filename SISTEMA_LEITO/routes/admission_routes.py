from flask import Blueprint, render_template, request, redirect, session
import sqlite3

admission_routes = Blueprint("admission", __name__)

@admission_routes.route("/admission", methods=["GET", "POST"])
def admission():
    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("database/leitos.db")
    cursor = conn.cursor()

    if request.method == "POST":
        patient = request.form.get("patient")
        hospital_id = request.form.get("hospital")
        bed_id = request.form.get("bed")

        cursor.execute(
            "INSERT INTO admissions (patient_name, hospital_id, bed_id) VALUES (?, ?, ?)",
            (patient, hospital_id, bed_id)
        )

        cursor.execute(
            "UPDATE beds SET status='ocupado' WHERE id=?",
            (bed_id,)
        )

        conn.commit()
        conn.close()
        return redirect("/admission")

    conn.close()
    return render_template("admission.html")

