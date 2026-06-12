import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

def get_batch_status(
    batch_id
):

    batch = client.batches.get(
        name=batch_id
    )

    return batch