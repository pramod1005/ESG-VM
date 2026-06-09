from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from agents.file_agent import (
    process_files
)

import shutil
import os

router = APIRouter()


@router.post("/upload-file")
async def upload_file(
    file: UploadFile = File(...)
):

    input_folder = "Input"

    os.makedirs(
        input_folder,
        exist_ok=True
    )

    file_path = os.path.join(
        input_folder,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    try:

        process_files()

        return {
            "message": "File Processed Successfully",
            "file_name": file.filename
        }

    except Exception as e:

        return {
            "message": "Processing Failed",
            "error": str(e)
        }
