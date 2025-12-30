# models/user_model.py
import sqlite3
import bcrypt

def criar_usuario(username, password):
    conn = sqlite3.connect("database/auth.db")
    cursor = conn.cursor()

    senha_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cursor.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, senha_hash)
    )

    conn.commit()
    conn.close()
