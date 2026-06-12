import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
)


def upload_batch_file(
    file_path
):

    uploaded_file = (
        client.files.upload(
            file=file_path,
            config=types.UploadFileConfig(
                mime_type="application/json"
            )
        )
    )

    print(
        f"\nUploaded:"
    )

    print(
        uploaded_file.name
    )

    return uploaded_file.name