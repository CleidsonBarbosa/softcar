import os

import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": os.getenv("SOFTCAR_DB_HOST", "localhost"),
    "user": os.getenv("SOFTCAR_DB_USER", "root"),
    "password": os.getenv("SOFTCAR_DB_PASSWORD", ""),
    "database": os.getenv("SOFTCAR_DB_NAME", "softcar"),
    "autocommit": True,
}


def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as exc:
        raise RuntimeError(f"Falha ao conectar ao banco de dados: {exc}") from exc


def verificar_login(email: str, senha: str):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM funcionarios WHERE email_func = %s AND senha = %s",
            (email, senha),
        )
        resultado = cursor.fetchone()
        cursor.close()
        conn.close()
        return resultado
    except Error as exc:
        print(f"Erro ao verificar login: {exc}")
        return None

