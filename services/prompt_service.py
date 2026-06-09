from sqlalchemy import text
from database.connection import engine


def load_base_prompt():

    with open(
        "prompts/base_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


def get_active_base_prompt():

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT prompt_text
                FROM prompt_versions
                WHERE prompt_type = 'BASE'
                AND is_active = TRUE
                ORDER BY version_no DESC
                LIMIT 1
            """)
        )

        row = result.fetchone()

        if row:
            return row[0]

        return None
    
    
def get_override_prompt(
    file_name
):

    with engine.connect() as conn:

        result = conn.execute(
            text("""
                SELECT override_prompt
                FROM override_prompts
                WHERE file_name = :file_name
                AND is_active = TRUE
                ORDER BY id DESC
                LIMIT 1
            """),
            {
                "file_name": file_name
            }
        )

        row = result.fetchone()

        if row:
            return row[0]

        return None

def deactivate_override_prompt(
    file_name
):

    with engine.begin() as conn:

        conn.execute(
            text("""
                UPDATE override_prompts
                SET is_active = FALSE
                WHERE file_name = :file_name
            """),
            {
                "file_name": file_name
            }
        )