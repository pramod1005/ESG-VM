import json
import os

with open(
    "credentials.json",
    "r"
) as file:

    os.environ[
        "GOOGLE_CREDENTIALS_JSON"
    ] = file.read()

from services.prompt_service import (
    get_active_base_prompt
)

print(
    get_active_base_prompt()
)