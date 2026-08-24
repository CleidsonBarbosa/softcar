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
