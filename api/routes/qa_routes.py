from fastapi import APIRouter

from services.qa_service import (
    create_feedback,
    get_all_feedback
)

from api.schemas.qa_schema import (
    QAFeedbackRequest
)

router = APIRouter()


@router.get("/qa-feedback")
def fetch_feedback():

    feedbacks = get_all_feedback()

    return {
        "feedbacks": [
            {
                "id": row[0],
                "file_name": row[1],
                "row_number": row[2],
                "feedback": row[3]
            }
            for row in feedbacks
        ]
    }

@router.post("/qa-feedback")
def add_feedback(
    request: QAFeedbackRequest
):

    create_feedback(
        request.file_name,
        request.row_number,
        request.feedback
    )

    return {
        "message": "QA Feedback Added"
    }