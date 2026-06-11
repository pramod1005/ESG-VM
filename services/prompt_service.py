def get_active_base_prompt():

    try:

        with open(
            "prompts/active_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    except FileNotFoundError:

        return ""

def append_prompt_instruction(
    instruction
):

    if not instruction.strip():
        return

    with open(
        "prompts/active_prompt.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write("\n\n")
        file.write(
            instruction.strip()
        )