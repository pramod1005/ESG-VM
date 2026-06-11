from fastapi import APIRouter

from services.prompt_service import (
    get_active_base_prompt,
    append_prompt_instruction
)

from api.schemas.prompt_schema import (
    PromptRequest
)

router = APIRouter()


@router.get("/prompt")
def get_prompt():

    return {
        "prompt":
        get_active_base_prompt()
    }


@router.post("/prompt")
def append_prompt(
    request: PromptRequest
):

    append_prompt_instruction(
        request.instruction
    )

    return {
        "message":
        "Prompt Updated Successfully"
    }