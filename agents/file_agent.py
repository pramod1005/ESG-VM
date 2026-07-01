import os
import shutil
import uuid

from services.output_service import (
    create_output_file
)

from agents.esg_generation_agent import (
    generate_esg_for_file
)

from services.prompt_service import (
    get_active_base_prompt
)

from services.batch_builder_service import (
    build_batches
)

from services.batch_request_builder import (
    create_batch_request_files
)

from services.batch_processor_service import (
    submit_batches,
    wait_for_batch_completion
)

from services.batch_download_service import (
    download_batch_output
)

from services.batch_result_parser_service import (
    parse_batch_output
)

from services.batch_dataframe_updater import (
    update_dataframe_from_results
)
from services.article_processing_service import (
    process_single_article
)

from services.excel_service import read_excel_file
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
    
    for file in files:
        
        processing_id = str(
            uuid.uuid4()
        )
        
        if not file.endswith(".xlsx"):
            continue

        file_path = os.path.join(INPUT_FOLDER, file)

        print(f"\nProcessing {file}")

        # Read Excel
        df = read_excel_file(file_path)
        
        current_run_articles = []

        prompt_text = (
            get_active_base_prompt()
        )
        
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
                raise Exception(
                    f"Missing Column: {column}"
                )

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

            try:
                result = process_single_article(
                    row=row,
                    index=index,
                    processing_id=processing_id,
                    file_name=file,
                    prompt_text=prompt_text
                )
            except Exception as e:
                print(
                    f"Error Processing Row {index+1}: {e}"
                )

                df.at[
                    index,
                    "ESGHeadline"
                ] = "Processing Error"

                df.at[
                    index,
                    "ESGSummary"
                ] = str(e)

                df.at[
                    index,
                    "ESGImpact"
                ] = "Not Available"

                continue

            if result["success"]:
                current_run_articles.append(
                    {
                        "processing_id":
                        processing_id,

                        "file_name":
                        file,

                        "row_number":
                        result["row_number"],

                        "article_url":
                        result["article_url"],

                        "article_text":
                        result["article_text"],

                        "language":
                        result["language"],

                        "token_count":
                        result["token_count"]
                    }
                )

            else:
                df.at[
                    index,
                    "ESGHeadline"
                ] = "Article Extraction Failed"

                df.at[
                    index,
                    "ESGSummary"
                ] = (
                    "No article content could be extracted "
                    "from the provided URL."
                )

                df.at[
                    index,
                    "ESGImpact"
                ] = "Not Available"

                if "AIdoneBy" in df.columns:
                    df.at[
                        index,
                        "AIdoneBy"
                    ] = "Extraction Failed"

        if not current_run_articles:
            print(
                "\nNo Articles Successfully Extracted."
            )

            output_file_path = create_output_file(
                dataframe=df,
                original_file_name=file,
                output_folder=OUTPUT_FOLDER
            )

            shutil.move(
                file_path,
                os.path.join(DONE_FOLDER, file)
            )

            print(
                f"\n{file} completed"
            )

            continue

        print(
            "\nBuilding Batches..."
        )

        batches = build_batches(
            current_run_articles
        )
        batch_files = create_batch_request_files(
            batches,
        )
        
        print(
            "\nSubmitting Batches..."
        )

        batch_ids = submit_batches(
            batch_files
        )

        all_results = []
        
        for batch_id in batch_ids:
            batch = wait_for_batch_completion(
                batch_id
            )
            
            output_file_name = (
                batch.dest.file_name
            )
            
            output_jsonl_path = (
                f"storage/batch_outputs/"
                f"{batch_id.replace('/', '_')}.jsonl"
            )
            
            download_batch_output(
                output_file_name,
                output_jsonl_path
            )
            
            results = parse_batch_output(
                output_jsonl_path
            )
            
            all_results.extend(
                results
            )
            
        df = update_dataframe_from_results(
            df,
            all_results
        )
        
        output_file_path = create_output_file(
            dataframe=df,
            original_file_name=file,
            output_folder=OUTPUT_FOLDER
        )
        
        print(
            "\nOutput File Created:"
        )
        
        print(
            output_file_path
        )
        
        print(
            f"\nBatch files created: "
        )
        for batch_path in batch_files:
            print(batch_path)
            
        print(
            f"\nTotal Batches: "
            f"{len(batches)}"
        )
        
        # Move File To Done
        shutil.move(
            file_path,
            os.path.join(DONE_FOLDER, file)
        )

        print(f"\n{file} completed")