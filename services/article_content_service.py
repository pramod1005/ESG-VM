from sqlalchemy import text

from database.connection import engine

def get_articles_by_file(
    file_name
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT
                    row_number,
                    article_text,
                    language
                FROM article_content
                WHERE file_name = :file_name
                ORDER BY row_number
            """),
            {
                "file_name": file_name
            }
        )

        return result.fetchall()