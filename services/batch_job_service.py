import json
import os


BATCH_FILE = (
    "Storage/batch_jobs.json"
)


def load_batch_jobs():

    if not os.path.exists(
        BATCH_FILE
    ):
        return []

    with open(
        BATCH_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        try:

            return json.load(
                file
            )

        except json.JSONDecodeError:

            return []


def save_batch_jobs(
    jobs
):

    with open(
        BATCH_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            jobs,
            file,
            indent=4,
            ensure_ascii=False
        )


def create_batch_job(
    file_name,
    batch_job_id,
    status="PENDING"
):

    jobs = load_batch_jobs()

    jobs.append(
        {
            "file_name": file_name,
            "batch_job_id": batch_job_id,
            "status": status
        }
    )

    save_batch_jobs(
        jobs
    )


def update_batch_job_status(
    batch_job_id,
    status
):

    jobs = load_batch_jobs()

    for job in jobs:

        if (
            job["batch_job_id"]
            ==
            batch_job_id
        ):

            job["status"] = status

            break

    save_batch_jobs(
        jobs
    )


def get_pending_batch_jobs():

    jobs = load_batch_jobs()

    return [
        job
        for job in jobs
        if job["status"]
        in
        [
            "PENDING",
            "RUNNING"
        ]
    ]