import sqlite3

def listar_hospitais():
    conn = sqlite3.connect("database/leitos.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM hospitals")
    dados = cursor.fetchall()
    conn.close()
    return dados

def listar_leitos_livres():
    conn = sqlite3.connect("database/leitos.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, bed_number FROM beds WHERE status='livre'")
    dados = cursor.fetchall()
    conn.close()
    return dados

def criar_admissao(patient, hospital_id, bed_id):
    conn = sqlite3.connect("database/leitos.db")
    cursor = conn.cursor()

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
