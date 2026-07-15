import json
import os
import uuid

from services.prompt_service import (
    get_active_base_prompt
)

BATCH_REQUEST_FOLDER = (
    "storage/batch_requests"
)


def create_batch_request_files(
    batches
):

    os.makedirs(
        BATCH_REQUEST_FOLDER,
        exist_ok=True
    )

    prompt_text = (
        get_active_base_prompt()
    )

    batch_files = []

    for batch in batches:

        batch_number = (
            batch["batch_number"]
        )

        file_name = (
            f"{uuid.uuid4()}_batch_"
            f"{batch_number:03d}.jsonl"
        )

        file_path = os.path.join(
            BATCH_REQUEST_FOLDER,
            file_name
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            for article in batch[
                "articles"
            ]:

                request_text = (
                    prompt_text
                    +
                    "\n\nARTICLE:\n"
                    +
                    article[
                        "article_text"
                    ]
                )

                custom_id = (
                    f"{article['processing_id']}"
                    f"_row_"
                    f"{article['row_number']}"
                )

                request = {
                    "custom_id":
                    custom_id,

                    "request":
                    {
                        "contents":
                        [
                            {
                                "parts":
                                [
                                    {
                                        "text":
                                        request_text
                                    }
                                ]
                            }
                        ]
                    }
                }

                file.write(
                    json.dumps(
                        request,
                        ensure_ascii=False
                    )
                    +
                    "\n"
                )

        print(
            f"\nCreated:"
        )

        print(
            file_path
        )

        batch_files.append(
            file_path
        )

    return batch_files