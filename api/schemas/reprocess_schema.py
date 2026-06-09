from pydantic import BaseModel


class ReprocessingRequestSchema(
    BaseModel
):
    file_name: str
    row_number: int
    fields_to_regenerate: str
    override_prompt: str