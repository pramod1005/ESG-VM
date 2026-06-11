import json
import os
import time

from dotenv import load_dotenv
from google import genai

from services.prompt_service import (
    get_active_base_prompt
)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_esg(
    article_text
):

    base_prompt = get_active_base_prompt()

    if not base_prompt:

        raise Exception(
            "No active prompt found"
        )

    prompt = (
        base_prompt
        + "\n\nARTICLE:\n"
        + article_text
    )

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()
            print("\nRAW GEMINI RESPONSE:")
            print(text)
            print("\n--------------------")
            
            text = text.replace(
                "```json",
                ""
            )

            text = text.replace(
                "```",
                ""
            )

            text = text.strip()

            result = json.loads(
                text
            )

            result.setdefault(
                "headline",
                ""
            )

            result.setdefault(
                "summary",
                ""
            )

            result.setdefault(
                "esg_impact",
                ""
            )

            return result

        except Exception as e:

            print(
                f"Attempt {attempt + 1} failed: {e}"
            )

            if attempt < 2:

                time.sleep(10)

    return {
        "headline": "",
        "summary": "",
        "esg_impact": ""
    }