import os
import shutil
import uuid

from services.output_service import (
    create_output_file
)

from services.article_storage_service import (
    save_article_content
)

from agents.esg_generation_agent import (
    generate_esg_for_file
)

from services.excel_service import read_excel_file
from services.article_service import extract_article
from services.language_service import detect_language
from services.translation_service import translate_to_english
from services.esg_generation_service import generate_esg


INPUT_FOLDER = "Input"
DONE_FOLDER = "Done"
OUTPUT_FOLDER = "Output"

REQUIRED_COLUMNS = [
    "OrgID",
    "Date",
    "ESGNewsLink",
    "ESGHeadline",
    "ESGSummary",
    "ESGImpact"
]


def process_files():

    files = os.listdir(INPUT_FOLDER)
    
    processing_id = str(
    uuid.uuid4()
    )
    
    for file in files:

        if not file.endswith(".xlsx"):
            continue

        file_path = os.path.join(INPUT_FOLDER, file)

        print(f"\nProcessing {file}")

        # Log File Detection
        """insert_log(
            file,
            "FILE_DETECTED",
            "SUCCESS"
        )

        # Store File Metadata
        insert_file_record(file)

        insert_log(
            file,
            "DB_INSERTED",
            "SUCCESS"
        )
        """

        # Read Excel
        df = read_excel_file(file_path)

        # Convert AI output columns to string/object type
        df["ESGHeadline"] = df["ESGHeadline"].astype("object")
        df["ESGSummary"] = df["ESGSummary"].astype("object")
        df["ESGImpact"] = df["ESGImpact"].astype("object")

        if "AIdoneBy" in df.columns:
            df["AIdoneBy"] = df["AIdoneBy"].astype("object")

        print("\nColumns Found:")
        print(df.columns.tolist())

        # Validate Columns
        for column in REQUIRED_COLUMNS:

            if column not in df.columns:

                """insert_log(
                    file,
                    "COLUMN_VALIDATION",
                    "FAILED"
                )
                """
                raise Exception(
                    f"Missing Column: {column}"
                )

        """insert_log(
            file,
            "COLUMN_VALIDATION",
            "SUCCESS"
        )
        """

        print("\nRows Found:")

        for index, row in df.iterrows():

            print(
                f"""
Row Number : {index + 1}
OrgID      : {row['OrgID']}
Date       : {row['Date']}
News Link  : {row['ESGNewsLink']}
"""
            )
            news_link = row["ESGNewsLink"]
            
            print(f"\nProcessing URL:")
            print(news_link)

            article_text = extract_article(news_link)

            if article_text:

                print("\nArticle Extracted Successfully")

                language = detect_language(article_text)
                
                save_article_content(
                    processing_id=processing_id,
                    file_name=file,
                    row_number=index + 1,
                    article_url=news_link,
                    article_text=article_text,
                    language=language
                )
                print(f"Detected Language: {language}")
                if language != "en":

                    print("\nTranslating Article To English")

                    translated_text = translate_to_english(article_text)

                    if translated_text:

                        print("\nTranslation Successful")
                        article_text = translated_text

                    else:

                        print("\nTranslation Failed, Using Original Text")
                # print("\nGenerating ESG Output...")

                """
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

                print("\nHeadline:")
                print(headline)

                print("\nImpact:")
                print(impact)

                df.at[index, "ESGHeadline"] = headline

                df.at[index, "ESGSummary"] = summary

                df.at[index, "ESGImpact"] = impact

                df.at[index, "AIdoneBy"] = "Gemini-2.5-Flash"
                """
            else:

                print("Failed To Extract Article")
                

        """insert_log(
            file,
            "EXCEL_READ",
            "SUCCESS"
        )"""
        print(
            "\nStarting ESG Generation :"
        )
        df = generate_esg_for_file(
            processing_id,
            df
        )
        output_file_path = create_output_file(
            dataframe=df,
            original_file_name=file,
            output_folder=OUTPUT_FOLDER
        )

        print(
            f"\nOutput File Created:"
        )

        print(output_file_path)
        
        # Move File To Done
        shutil.move(
            file_path,
            os.path.join(DONE_FOLDER, file)
        )

        """insert_log(
            file,
            "FILE_MOVED",
            "SUCCESS"
        )"""

        print(f"\n{file} completed")