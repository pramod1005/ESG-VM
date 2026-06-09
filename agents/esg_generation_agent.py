from services.article_content_service import (
    get_articles_by_file
)

from services.translation_service import (
    translate_to_english
)

from services.esg_generation_service import (
    generate_esg
)

from services.processing_status_service import (
    update_processing_status
)

def generate_esg_for_file(
    file_name,
    df
):

    articles = get_articles_by_file(
        file_name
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
            update_processing_status(
                file_name,
                row_number,
                "PROCESSING"
            )
            if language != "en":
                translated_text = translate_to_english(
                    article_text
                )
                if translated_text:
                    article_text = translated_text
            esg_result = generate_esg(
                article_text,
                file_name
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
            
            if(
                headline == "" 
                and summary == ""
                and impact == ""
            ):
                update_processing_status(
                    file_name,
                    row_number,
                    "FAILED",
                    "Empty ESG Result"
                )
                continue
            
            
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
            
            update_processing_status(
                file_name,
                row_number,
                "COMPLETED"
            )
        except Exception as e:
            update_processing_status(
                file_name,
                row_number,
                "FAILED",
                str(e)
            )
            
            print(
                f"Row {row_number} Failed: {e}"
            )

    return df