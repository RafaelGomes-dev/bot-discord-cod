import sqlite3
import os

DB_PATH = "bot_database.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jogadores (
            discord_id  TEXT PRIMARY KEY,
            nome        TEXT NOT NULL,
            nick_cod    TEXT NOT NULL,
            kd          REAL DEFAULT 0.0,
            wins        INTEGER DEFAULT 0,
            kills       INTEGER DEFAULT 0,
            deaths      INTEGER DEFAULT 0,
            registrado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS duelos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            desafiante  TEXT NOT NULL,
            desafiado   TEXT NOT NULL,
            vencedor    TEXT NOT NULL,
            data        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
    print("Banco de dados inicializado!")

    