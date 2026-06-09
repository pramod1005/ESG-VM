from sqlalchemy import text
from database.connection import engine


def create_feedback(
    file_name,
    row_number,
    feedback
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO qa_feedback
                (
                    file_name,
                    row_number,
                    feedback
                )
                VALUES
                (
                    :file_name,
                    :row_number,
                    :feedback
                )
            """),
            {
                "file_name": file_name,
                "row_number": row_number,
                "feedback": feedback
            }
        )

def get_all_feedback():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM qa_feedback
                ORDER BY created_at DESC
            """)
        )

        return result.fetchall()