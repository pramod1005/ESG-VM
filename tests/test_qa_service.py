import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from services.qa_service import (
    create_feedback,
    get_all_feedback
)


create_feedback(
    "CompanyA.xlsx",
    57,
    "Impact should focus more on environmental implications"
)

feedbacks = get_all_feedback()

for feedback in feedbacks:

    print(feedback)