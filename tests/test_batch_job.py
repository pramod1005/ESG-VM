import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from services.batch_job_service import (
    create_batch_job,
    update_batch_job_status,
    get_pending_batch_jobs
)

create_batch_job(
    "test.xlsx",
    "JOB_123"
)

jobs = get_pending_batch_jobs()

print("\nPending Jobs:")
print(jobs)

update_batch_job_status(
    "JOB_123",
    "RUNNING"
)

jobs = get_pending_batch_jobs()

print("\nAfter Update:")
print(jobs)