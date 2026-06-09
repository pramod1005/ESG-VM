import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from services.reprocess_service import (
    get_pending_requests,
    mark_request_completed
)


pending_requests = get_pending_requests()

print("\nPending Requests:\n")

for request in pending_requests:
    print(request)

if pending_requests:

    first_request = pending_requests[0]

    request_id = first_request[0]

    mark_request_completed(
        request_id
    )

    print(
        f"\nRequest {request_id} marked as COMPLETED"
    )

else:

    print(
        "\nNo Pending Requests Found"
    )