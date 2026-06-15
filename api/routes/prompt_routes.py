from fastapi import APIRouter

from services.prompt_service import (
    get_active_base_prompt,
    append_prompt_instruction,
    replace_prompt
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


@router.put("/prompt")
def update_prompt(
    request: PromptRequest
):

    replace_prompt(
        request.instruction
    )

    return {
        "message":
        "Prompt Replaced Successfully"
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