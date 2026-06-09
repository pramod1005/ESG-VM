from sqlalchemy import text
from database.connection import engine
from services.language_service import detect_language


def create_batch_job(
    file_name,
    batch_job_id,
    status="PENDING"
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO batch_jobs
                (
                    file_name,
                    batch_job_id,
                    status
                )
                VALUES
                (
                    :file_name,
                    :batch_job_id,
                    :status
                )
            """),
            {
                "file_name": file_name,
                "batch_job_id": batch_job_id,
                "status": status
            }
        )
        
def update_batch_job_status(
    batch_job_id,
    status
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                UPDATE batch_jobs
                SET status = :status
                WHERE batch_job_id = :batch_job_id
            """),
            {
                "status": status,
                "batch_job_id": batch_job_id
            }
        )

def get_pending_batch_jobs():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM batch_jobs
                WHERE status IN
                (
                    'PENDING',
                    'RUNNING'
                )
            """)
        )

        return result.fetchall()
    