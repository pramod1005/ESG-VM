from pydantic import BaseModel

from typing import List

class ReprocessingRequestSchema(
    BaseModel
):
    file_name: str
    row_number: int
    fields_to_regenerate: List[str]
    override_prompt: str