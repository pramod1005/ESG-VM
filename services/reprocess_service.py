from sqlalchemy import text
from database.connection import engine

def create_reprocessing_request(
    file_name,
    row_number,
    fields_to_regenerate,
    override_prompt
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO reprocessing_requests
                (
                    file_name,
                    row_number,
                    override_prompt,
                    status,
                    fields_to_regenerate
                )
                VALUES
                (
                    :file_name,
                    :row_number,
                    :override_prompt,
                    'PENDING',
                    :fields_to_regenerate
                )
            """),
            {
                "file_name": file_name,
                "row_number": row_number,
                "override_prompt": override_prompt,
                "fields_to_regenerate": fields_to_regenerate
            }
        )
        
def get_pending_requests():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM reprocessing_requests
                WHERE status = 'PENDING'
                ORDER BY created_at
            """)
        )

        return result.fetchall()
    
def mark_request_completed(
    request_id
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                UPDATE reprocessing_requests
                SET status = 'COMPLETED'
                WHERE id = :request_id
            """),
            {
                "request_id": request_id
            }
        )

def get_request_by_id(
    request_id
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM reprocessing_requests
                WHERE id = :request_id
            """),
            {
                "request_id": request_id
            }
        )

        return result.fetchone()