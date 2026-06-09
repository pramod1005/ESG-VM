from sqlalchemy import text

from database.connection import engine

def create_processing_record(
    file_name,
    row_number
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO processing_status
                (
                    file_name,
                    row_number,
                    status
                )
                VALUES
                (
                    :file_name,
                    :row_number,
                    'PENDING'
                )
            """),
            {
                "file_name": file_name,
                "row_number": row_number
            }
        )
        
def update_processing_status(
    file_name,
    row_number,
    status,
    error_message=None
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                UPDATE processing_status
                SET
                    status = :status,
                    error_message = :error_message,
                    updated_at = CURRENT_TIMESTAMP
                WHERE
                    file_name = :file_name
                AND
                    row_number = :row_number
            """),
            {
                "file_name": file_name,
                "row_number": row_number,
                "status": status,
                "error_message": error_message
            }
        )

def get_failed_rows(
    file_name
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM processing_status
                WHERE
                    file_name = :file_name
                AND
                    status = 'FAILED'
            """),
            {
                "file_name": file_name
            }
        )

        return result.fetchall()
    
    