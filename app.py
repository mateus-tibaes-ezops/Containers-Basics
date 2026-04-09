from flask import Flask, jsonify
import os
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "meubanco")
DB_USER = os.getenv("DB_USER", "meuusuario")
DB_PASSWORD = os.getenv("DB_PASSWORD", "minhasenha")
DB_PORT = os.getenv("DB_PORT", "5432")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )


@app.route("/")
def home():
    return jsonify({
        "message": "App web com Docker + PostgreSQL funcionando!"
    })


@app.route("/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        return jsonify({"status": "ok", "database": "connected"}), 200
    except OperationalError as e:
        return jsonify({"status": "error", "database": "not connected", "details": str(e)}), 500


@app.route("/init-db")
def init_db():
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS visitantes (
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL
            );
        """)

        cur.execute("""
            INSERT INTO visitantes (nome)
            VALUES ('Mateus')
            ON CONFLICT DO NOTHING;
        """)

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"message": "Banco inicializado com sucesso!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)