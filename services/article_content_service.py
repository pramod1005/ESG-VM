import json
import os


ARTICLE_FILE = (
    "Storage/article_content.json"
)

def load_articles():

    if not os.path.exists(
        ARTICLE_FILE
    ):
        return []

    with open(
        ARTICLE_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(
            file
        )
        
        
def get_articles_by_processing_id(
    processing_id
):

    articles = load_articles()

    result = []

    for article in articles:

        if (
            article["processing_id"]
            ==
            processing_id
        ):

            result.append(
                (
                    article["row_number"],
                    article["article_text"],
                    article["language"]
                )
            )

    return result

def get_articles_by_file(
    file_name
):

    if not os.path.exists(
        ARTICLE_FILE
    ):
        return []

    with open(
        ARTICLE_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        articles = json.load(
            file
        )

    result = []

    for article in articles:

        if (
            article["file_name"]
            ==
            file_name
        ):

            result.append(
                (
                    article["row_number"],
                    article["article_text"],
                    article["language"]
                )
            )

    result.sort(
        key=lambda x: x[0]
    )

    return result