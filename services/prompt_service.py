from services.google_drive_service import (
    read_prompt_file,
    update_prompt_file
)


def get_active_base_prompt():

    return read_prompt_file()


def append_prompt_instruction(
    instruction
):

    if not instruction.strip():
        return

    existing_prompt = (
        read_prompt_file()
    )

    updated_prompt = (
        existing_prompt
        + "\n\n"
        + instruction.strip()
    )

    update_prompt_file(
        updated_prompt
    )


def replace_prompt(
    content
):

    update_prompt_file(
        content
    )