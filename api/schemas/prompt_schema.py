from pydantic import BaseModel


class PromptRequest(
    BaseModel
):
    instruction: str