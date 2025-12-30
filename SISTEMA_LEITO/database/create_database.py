import sqlite3
import os

DB_PATH = "database/sistema_leitos.db"

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ---------- USERS ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash BLOB NOT NULL
)
""")

# ---------- HOSPITALS ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS hospitals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# ---------- BEDS ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS beds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bed_number TEXT NOT NULL,
    hospital_id INTEGER NOT NULL,
    status TEXT CHECK(status IN ('livre', 'ocupado')) DEFAULT 'livre',
    FOREIGN KEY (hospital_id) REFERENCES hospitals(id)
)
""")

# ---------- ADMISSIONS ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS admissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT NOT NULL,
    hospital_id INTEGER NOT NULL,
    bed_id INTEGER NOT NULL,
    admission_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (hospital_id) REFERENCES hospitals(id),
    FOREIGN KEY (bed_id) REFERENCES beds(id)
)
""")

conn.commit()
conn.close()

print("✅ Banco sistema_leitos.db criado com sucesso!")
