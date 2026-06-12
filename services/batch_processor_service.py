from services.batch_upload_service import (
    upload_batch_file
)

from services.batch_job_service import (
    submit_batch_job,
    create_batch_job
)

from services.batch_status_service import (
    get_batch_status
)

from services.batch_job_service import (
    update_batch_job_status
)

import time

def submit_batches(
    batch_files
):

    batch_ids = []

    for batch_file in batch_files:

        print(
            f"\nUploading:"
        )

        print(batch_file)

        uploaded_file_name = (
            upload_batch_file(
                batch_file
            )
        )

        batch = (
            submit_batch_job(
                uploaded_file_name=
                uploaded_file_name,

                display_name=
                batch_file
            )
        )

        create_batch_job(
            file_name=batch_file,

            batch_job_id=batch.name,

            status="PENDING"
        )

        batch_ids.append(
            batch.name
        )

        print(
            f"\nBatch Created:"
        )

        print(
            batch.name
        )

    return batch_ids

def wait_for_batch_completion(
    batch_id
):

    while True:

        batch = get_batch_status(
            batch_id
        )

        state = str(
            batch.state
        )

        print(
            f"\nBatch State: "
            f"{state}"
        )

        if "SUCCEEDED" in state:

            update_batch_job_status(
                batch_id,
                "SUCCEEDED"
            )

            return batch

        if "FAILED" in state:

            update_batch_job_status(
                batch_id,
                "FAILED"
            )

            raise Exception(
                f"Batch Failed: "
                f"{batch_id}"
            )

        if "CANCELLED" in state:

            update_batch_job_status(
                batch_id,
                "CANCELLED"
            )

            raise Exception(
                f"Batch Cancelled: "
                f"{batch_id}"
            )

        update_batch_job_status(
            batch_id,
            "RUNNING"
        )

        time.sleep(
            30
        )