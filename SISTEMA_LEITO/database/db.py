import sqlite3

DB_NAME = "sistema_leitos.db"

def get_connection():
    return sqlite3.connect(DB_NAME)
