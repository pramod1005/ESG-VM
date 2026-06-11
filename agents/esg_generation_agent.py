from services.translation_service import (
    translate_to_english
)

from services.esg_generation_service import (
    generate_esg
)

from services.article_content_service import (
    get_articles_by_processing_id
)

def generate_esg_for_file(
    processing_id,
    df
):

    articles = get_articles_by_processing_id(
        processing_id
    )

    print(
        f"\nArticles Found: "
        f"{len(articles)}"
    )

    for article in articles:

        row_number = article[0]

        article_text = article[1]

        language = article[2]

        try:

            if language != "en":

                translated_text = translate_to_english(
                    article_text
                )

                if translated_text:

                    article_text = translated_text

            esg_result = generate_esg(
                article_text
            )

            headline = esg_result.get(
                "headline",
                ""
            )

            summary = esg_result.get(
                "summary",
                ""
            )

            impact = esg_result.get(
                "esg_impact",
                ""
            )

            excel_index = (
                row_number - 1
            )

            df.at[
                excel_index,
                "ESGHeadline"
            ] = headline

            df.at[
                excel_index,
                "ESGSummary"
            ] = summary

            df.at[
                excel_index,
                "ESGImpact"
            ] = impact

            df.at[
                excel_index,
                "AIdoneBy"
            ] = "Gemini-2.5-Flash"

        except Exception as e:

            print(
                f"Row {row_number} Failed: {e}"
            )

    return df