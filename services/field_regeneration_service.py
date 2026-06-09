import json
import os

from dotenv import load_dotenv
from google import genai

from services.prompt_service import (
    get_active_base_prompt
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def regenerate_fields(
    article_text,
    fields_to_regenerate,
    override_prompt
):

    base_prompt = get_active_base_prompt()

    if not base_prompt:
        raise Exception(
            "No active prompt found"
        )

    prompt = f"""
{base_prompt}

REPROCESSING MODE

Fields To Regenerate:
{fields_to_regenerate}

Override Instructions:
{override_prompt}

IMPORTANT:

Regenerate ONLY the requested fields.

Do NOT regenerate any field that is not listed.

Return ONLY valid JSON.

ARTICLE:

{article_text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = response.text.strip()

        text = text.replace(
            "```json",
            ""
        )

        text = text.replace(
            "```",
            ""
        )

        text = text.strip()

        result = json.loads(text)

        return result

    except Exception as e:

        print(
            f"Field Regeneration Error: {e}"
        )

        return {}