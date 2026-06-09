from sqlalchemy import text
from database.connection import engine


def insert_file_record(file_name):
    with engine.connect() as conn:
        conn.execute(
            text("""
                INSERT INTO files(file_name, status)
                VALUES(:file_name, :status)
            """),
            {
                "file_name": file_name,
                "status": "COMPLETED"
            }
        )
        conn.commit()


def insert_log(file_name, step_name, status):
    with engine.connect() as conn:
        conn.execute(
            text("""
                INSERT INTO processing_logs
                (file_name, step_name, status)
                VALUES(:file_name, :step_name, :status)
            """),
            {
                "file_name": file_name,
                "step_name": step_name,
                "status": status
            }
        )
        conn.commit()