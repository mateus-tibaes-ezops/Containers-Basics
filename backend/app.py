from flask import Flask, jsonify
from flask_cors import CORS
import os
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)
CORS(app)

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


@app.route("/api")
def api_home():
    return jsonify({
        "message": "Backend funcionando com sucesso!"
    })


@app.route("/api/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        return jsonify({
            "status": "ok",
            "database": "connected"
        }), 200
    except OperationalError as e:
        return jsonify({
            "status": "error",
            "database": "not connected",
            "details": str(e)
        }), 500


@app.route("/api/message")
def message():
    return jsonify({
        "message": "Olá! O frontend conseguiu falar com o backend."
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)