import io
import os
import json


from google.oauth2 import (
    service_account
)

from googleapiclient.discovery import (
    build
)

from googleapiclient.http import (
    MediaIoBaseDownload,
    MediaIoBaseUpload
)

FILE_ID = "1nDA-Z21MaPErLAIGaDSUQ3w6gTLTQsPM"

SCOPES = [
    "https://www.googleapis.com/auth/drive"
]


def get_drive_service():

    if "GOOGLE_CREDENTIALS_JSON" in os.environ:

        credentials_info = json.loads(
            os.environ["GOOGLE_CREDENTIALS_JSON"]
        )

        credentials = (
            service_account.Credentials
            .from_service_account_info(
                credentials_info,
                scopes=SCOPES
            )
        )

    else:

        credentials = (
            service_account.Credentials
            .from_service_account_file(
                "credentials.json",
                scopes=SCOPES
            )
        )

    return build(
        "drive",
        "v3",
        credentials=credentials
    )

def read_prompt_file():

    service = get_drive_service()

    request = (
        service.files()
        .get_media(
            fileId=FILE_ID
        )
    )

    file_stream = io.BytesIO()

    downloader = MediaIoBaseDownload(
        file_stream,
        request
    )

    done = False

    while not done:

        status, done = (
            downloader.next_chunk()
        )

    return (
        file_stream
        .getvalue()
        .decode("utf-8")
    )


def update_prompt_file(
    content
):

    service = get_drive_service()

    media = MediaIoBaseUpload(
        io.BytesIO(
            content.encode("utf-8")
        ),
        mimetype="text/plain",
        resumable=False
    )

    service.files().update(
        fileId=FILE_ID,
        media_body=media
    ).execute()