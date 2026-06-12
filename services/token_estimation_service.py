from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)


def count_request_tokens(
    request_text
):

    response = (
        client.models.count_tokens(
            model="gemini-2.5-flash",
            contents=request_text
        )
    )

    return response.total_tokens


def estimate_article_tokens(
    article_text,
    prompt_text
):

    request_text = (
        prompt_text
        +
        "\n\nARTICLE:\n"
        +
        article_text
    )

    tokens = count_request_tokens(
        request_text
    )

    print(
        f"\nEstimated Tokens: "
        f"{tokens}"
    )

    return tokens