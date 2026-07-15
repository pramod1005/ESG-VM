import json
import os
import threading


ARTICLE_FILE = (
    "storage/article_content.json"
)

ARTICLE_LOCK = threading.Lock()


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


def save_articles(
    articles
):

    with open(
        ARTICLE_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            articles,
            file,
            indent=4,
            ensure_ascii=False
        )


def get_available_files():

    articles = load_articles()

    files = set()

    for article in articles:

        files.add(
            article["file_name"]
        )

    return sorted(
        list(files)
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


def save_article_content(
    processing_id,
    file_name,
    row_number,
    article_url,
    article_text,
    language
):

    with ARTICLE_LOCK:

        articles = load_articles()

        articles.append(
            {
                "processing_id": processing_id,
                "file_name": file_name,
                "row_number": row_number,
                "article_url": article_url,
                "article_text": article_text,
                "language": language
            }
        )

        save_articles(
            articles
        )

def get_article_content(
    file_name,
    row_number
):

    articles = load_articles()

    for article in reversed(
        articles
    ):

        if (
            article["file_name"]
            ==
            file_name
            and
            article["row_number"]
            ==
            row_number
        ):

            return article[
                "article_text"
            ]

    return None


def get_article_record(
    file_name,
    row_number
):

    articles = load_articles()

    for article in reversed(
        articles
    ):

        if (
            article["file_name"]
            ==
            file_name
            and
            article["row_number"]
            ==
            row_number
        ):

            return article

    return None