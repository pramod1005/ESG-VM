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

from services.global_batch_builder import (
    build_global_batches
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
from concurrent.futures import (
    ThreadPoolExecutor,
    as_completed
)

from services.retry_failed_results_service import (
    retry_failed_results
)

from services.translation_cache_service import (
    clear_translation_cache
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

    files = sorted(
        os.listdir(INPUT_FOLDER)
    )
    
    excel_jobs = {}
    all_articles = []
    article_lookup = {}
    
    
    try:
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

            # Store the job reference after all DataFrame initialization
            excel_jobs[processing_id] = {
                "df": df,
                "file": file,
                "file_path": file_path,
                "processing_id": processing_id
            }

            print("\nRows Found:")
            
            max_workers = min(
                10,
                len(df)
            )
            
            with ThreadPoolExecutor(
                max_workers=max_workers
            ) as executor:
                
                future_to_row = {}

                for index, row in df.iterrows():

                    print(
                        f"""
Row Number : {index + 1}
OrgID      : {row['OrgID']}
Date       : {row['Date']}
News Link  : {row['ESGNewsLink']}
"""
                    )

                    future = executor.submit(
                        process_single_article,
                        row=row,
                        index=index,
                        processing_id=processing_id,
                        file_name=file,
                        prompt_text=prompt_text
                    )

                    future_to_row[
                        future
                    ] = (
                        index,
                        row
                    )

                for future in as_completed(
                    future_to_row
                ):
                    index, row = future_to_row[
                        future
                    ]

                    try:
                        result = future.result()
                        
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
                        
                        if "AIdoneBy" in df.columns:
                            df.at[
                                index,
                                "AIdoneBy"
                            ] = "Processing Error"
                            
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
                    original_file_path=file_path,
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
            
            all_articles.extend(
                current_run_articles
            )
            for article in current_run_articles:
                custom_id = (
                    f"{article['processing_id']}"
                    f"_row_"
                    f"{article['row_number']}"
                )
                article_lookup[
                    custom_id
                ] = article
                
        # All files have been extracted. Now submit batches globally.
        if all_articles:
            print(
                "\nBuilding Global Batches..."
            )
            global_batches = build_global_batches(
                all_articles
            )
            
            print(
                f"Total Global Batches: {len(global_batches)}"
            )
            
            batch_files = create_batch_request_files(
                global_batches,
            )
            
            print(
                "\nSubmitting Global Batches..."
            )
            
            batch_ids = submit_batches(
                batch_files
            )
            if not batch_ids:
                print(
                    "No batches are submitted."
                )
                return 
            print(
                "\nWaiting for Global Batches"
            )
            
            all_results = []
            all_failed_requests = []
            
            # --- IMPROVEMENT 2: Guard against zero batch IDs ---
            
            # Step 1: Initialize completed_batches and wait for Gemini
            completed_batches = []
            
            with ThreadPoolExecutor(
                max_workers=max(
                    1,
                    min(10, len(batch_ids))
                )
            ) as executor:
                
                future_to_batch = {}
                
                for batch_id in batch_ids:
                    future = executor.submit(
                        wait_for_batch_completion,
                        batch_id
                    )
                    future_to_batch[
                        future
                    ] = batch_id
                
                for future in as_completed(
                    future_to_batch
                ):
                    batch_id = future_to_batch[
                        future
                    ]
                    
                    try:
                        batch = future.result()
                    except Exception as e:
                        print(
                            f"\nBatch Failed : {e}"
                        )
                        continue

                    completed_batches.append(
                        {
                            "batch_id": batch_id,
                            "output_file": batch.dest.file_name
                        }
                    )

                    print(
                        f"Completed batch : {batch_id}"
                    )

            # Step 2: Download outputs concurrently
            with ThreadPoolExecutor(
                max_workers=max(
                    1,
                    min(
                        10,
                        len(completed_batches)
                    )
                )
            ) as executor:

                future_to_download = {}

                for batch_dict in completed_batches:
                    batch_id = batch_dict["batch_id"]
                    output_file_name = batch_dict["output_file"]

                    future = executor.submit(
                        download_batch_output,
                        output_file_name,
                        f"storage/batch_outputs/{batch_id.replace('/', '_')}.jsonl"
                    )

                    future_to_download[future] = (
                        batch_id,
                        output_file_name
                    )

                for future in as_completed(
                    future_to_download
                ):

                    batch_id, output_file_name = future_to_download[
                        future
                    ]

                    try:

                        future.result()
                        print(
                            f"Downloaded batch : {batch_id} -> {output_file_name}"
                        )

                    except Exception as e:

                        print(
                            f"Download Failed : {batch_id} : {e}"
                        )

                        continue

            # Step 3: Iterate and parse output files
            for batch_dict in completed_batches:
                batch_id = batch_dict["batch_id"]
                output_file_name = batch_dict["output_file"]

                output_jsonl_path = (
                    f"storage/batch_outputs/"
                    f"{batch_id.replace('/', '_')}.jsonl"
                )
                
                try:
                    results, failed_requests = parse_batch_output(
                        output_jsonl_path
                    )
                    
                    all_results.extend(results)

                    all_failed_requests.extend(
                        failed_requests
                    )
                    
                except Exception as e:
                    print(
                        f"\nFailed parsing batch {batch_id}: {e}"
                    )
                    continue
                
            # The following logic is now executing AFTER all batches are processed
            print(
                f"Total Results Parsed: {len(all_results)}"
            )
            
            retried_results = []

            if all_failed_requests:

                print(
                    f"\nRetrying "
                    f"{len(all_failed_requests)} "
                    f"failed requests..."
                )

                # --- IMPROVEMENT 1: Wrap retry service in try-except block ---
                try:

                    retried_results = retry_failed_results(
                        all_failed_requests,
                        article_lookup
                    )

                    print(
                        f"Retry Success Count: "
                        f"{len(retried_results)}"
                    )

                except Exception as e:

                    print(
                        f"\nRetry Service Failed : {e}"
                    )
                # -------------------------------------------------------------

            retry_lookup = {
                result["custom_id"]: result
                for result in retried_results
            }
            
            updated_results = []
            
            for result in all_results:

                updated_results.append(
                    retry_lookup.get(
                        result["custom_id"],
                        result
                    )
                )
                    
            all_results = updated_results
            
            results_by_processing_id = {}
            
            for result in all_results:
                custom_id = result[
                    "custom_id"
                ]
                processing_id = (
                    custom_id.split(
                        "_row_"
                    )[0]
                )
                if(
                    processing_id not in results_by_processing_id
                ):
                    results_by_processing_id[
                        processing_id
                    ] = []
                results_by_processing_id[
                    processing_id
                ].append(
                    result
                )
                
            for (
                processing_id,
                results
            ) in results_by_processing_id.items():

                if processing_id not in excel_jobs:
                    print(
                        f"Unknown Processing ID : {processing_id}"
                    )
                    continue

                job = excel_jobs[
                    processing_id
                ]
                df = job[
                    "df"
                ]
                update_dataframe_from_results(
                    df,
                    results
                )
                
            for job in excel_jobs.values():
                output_file_path = (
                    create_output_file(
                        dataframe=job["df"],
                        original_file_path=job["file_path"],
                        original_file_name=job["file"],
                        output_folder=OUTPUT_FOLDER
                    )
                )
                print(
                    "\nOutput File Created:"
                )
                print(
                    output_file_path
                )
                try: 
                    shutil.move(
                        job["file_path"],
                        os.path.join(
                            DONE_FOLDER,
                            job["file"]
                        )
                    )
                    print(
                        f"\n{job['file']} completed"
                    )
                    
                except Exception as e:
                    print(
                        f"Failed moving {job['file']} : {e}"
                    )

    finally:
        try:
            clear_translation_cache()
            print(
                "Translation cache cleared."
            )
        except Exception as e:
            print(
                f"Failed to clear translation cache: {e}"
            )