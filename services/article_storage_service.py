from sqlalchemy import text
from database.connection import engine
from services.language_service import detect_language

def save_article_content(
    file_name,
    row_number,
    article_url,
    article_text,
    language
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                INSERT INTO article_content
                (
                    file_name,
                    row_number,
                    article_url,
                    article_text,
                    language
                )
                VALUES
                (
                    :file_name,
                    :row_number,
                    :article_url,
                    :article_text,
                    :language
                )
            """),
            {
                "file_name": file_name,
                "row_number": row_number,
                "article_url": article_url,
                "article_text": article_text,
                "language": language
            }
        )
        
def get_article_content(
    file_name,
    row_number
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT article_text
                FROM article_content
                WHERE file_name = :file_name
                AND row_number = :row_number
                ORDER BY id DESC
                LIMIT 1
            """),
            {
                "file_name": file_name,
                "row_number": row_number
            }
        )

        row = result.fetchone()

        if row:
            return row[0]

        return None

def get_article_record(
    file_name,
    row_number
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT *
                FROM article_content
                WHERE file_name = :file_name
                AND row_number = :row_number
                ORDER BY id DESC
                LIMIT 1
            """),
            {
                "file_name": file_name,
                "row_number": row_number
            }
        )

        return result.fetchone()