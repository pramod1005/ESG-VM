import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)

def download_batch_output(
    output_file_name,
    output_path
):

    file_bytes = (
        client.files.download(
            file=output_file_name
        )
    )

    with open(
        output_path,
        "wb"
    ) as file:

        file.write(
            file_bytes
        )

    return output_path