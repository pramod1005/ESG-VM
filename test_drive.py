from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

import io

FILE_ID = "1guDIPjmdvnBSgO5dTVEhRk827FbriVD1"

SCOPES = [
    "https://www.googleapis.com/auth/drive"
]

credentials = (
    service_account.Credentials
    .from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )
)

service = build(
    "drive",
    "v3",
    credentials=credentials
)

request = service.files().get_media(
    fileId=FILE_ID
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

content = (
    file_stream
    .getvalue()
    .decode("utf-8")
)

print(content)