from services.processing_status_service import (
    get_failed_rows,
    update_processing_status
)

from services.article_content_service import (
    get_articles_by_file
)

from services.translation_service import (
    translate_to_english
)

from services.esg_generation_service import (
    generate_esg
)

def retry_failed_rows(
    file_name,
    df
):

    failed_rows = get_failed_rows(
        file_name
    )

    print(
        f"\nFailed Rows Found: "
        f"{len(failed_rows)}"
    )