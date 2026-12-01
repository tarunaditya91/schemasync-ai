import sqlite3
from database.connection import get_connection

def get_worker_by_id(worker_id):
    connection = get_connection()
    connection.row_factory = sqlite3.Row

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM workers WHERE worker_id = ?",
            (worker_id,)
        )

        worker = cursor.fetchone()

        if worker is None:
            return None

        return dict(worker)

    finally:
        connection.close()