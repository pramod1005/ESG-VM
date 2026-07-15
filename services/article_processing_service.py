from services.article_service import (
    extract_article
)

from services.language_service import (
    detect_language
)

from services.translation_service import (
    translate_to_english
)

from services.token_estimation_service import (
    estimate_article_tokens
)

from services.article_storage_service import (
    save_article_content
)
from services.translation_cache_service import (
    get_cached_translation,
    save_translation
)


def process_single_article(
    row,
    index,
    processing_id,
    file_name,
    prompt_text
):

    news_link = row["ESGNewsLink"]

    print(f"\nProcessing URL:")
    print(news_link)

    article_text = extract_article(
        news_link
    )

    if article_text:

        print(
            "\nArticle Extracted Successfully"
        )

        language = detect_language(
            article_text
        )

        save_article_content(
            processing_id=processing_id,
            file_name=file_name,
            row_number=index + 1,
            article_url=news_link,
            article_text=article_text,
            language=language
        )

        print(
            f"Detected Language: {language}"
        )

        if language != "en":


            cached_translation = get_cached_translation(
                article_text
            )

            if cached_translation is not None and cached_translation.strip():

                print(
                    "Translation Cache Hit"
                )

                article_text = cached_translation

            else:
                print(
                    "\nTranslating Article to English..."
                )
                translated_text = translate_to_english(
                    article_text
                )

                if translated_text:

                    print(
                        "\nTranslation Successful"
                    )

                    save_translation(
                        article_text,
                        translated_text
                    )

                    article_text = translated_text

                else:

                    print(
                        "\nTranslation Failed, Using Original Text"
                    )

        article_tokens = (
            estimate_article_tokens(
                article_text,
                prompt_text
            )
        )

        print(
            f"Article Tokens: "
            f"{article_tokens}"
        )

        return {

            "success": True,

            "row_number": index + 1,

            "article_url": news_link,

            "article_text": article_text,

            "language": language,

            "token_count": article_tokens

        }

    print(
        "Failed To Extract Article"
    )

    return {

        "success": False,

        "row_number": index + 1,

        "article_url": news_link

    }