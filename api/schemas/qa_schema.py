from pydantic import BaseModel


class QAFeedbackRequest(
    BaseModel
):
    file_name: str
    row_number: int
    feedback: str