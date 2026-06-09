from fastapi import APIRouter

from api.schemas.reprocess_schema import (
    ReprocessingRequestSchema
)

from services.reprocess_service import (
    create_reprocessing_request,
    get_pending_requests
)

from services.reprocessing_engine import (
    process_reprocessing_requests
)

from services.article_storage_service import (
    get_available_files
)

router = APIRouter()


@router.get("/available-files")
def available_files():

    files = get_available_files()

    return {
        "files": files
    }


@router.post("/reprocessing-request")
def create_request(
    request: ReprocessingRequestSchema
):

    fields = ",".join(
        request.fields_to_regenerate
    )

    create_reprocessing_request(
        request.file_name,
        request.row_number,
        fields,
        request.override_prompt
    )

    return {
        "message":
        "Reprocessing Request Created"
    }


@router.get("/reprocessing-requests")
def fetch_requests():

    requests = get_pending_requests()

    return {
        "requests": [
            {
                "id": row[0],
                "file_name": row[1],
                "row_number": row[2],
                "override_prompt": row[3],
                "status": row[4],
                "fields_to_regenerate": row[6]
            }
            for row in requests
        ]
    }


@router.post("/run-reprocessing")
def run_reprocessing():

    process_reprocessing_requests()

    return {
        "message":
        "Reprocessing Completed"
    }