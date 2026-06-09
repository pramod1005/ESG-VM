import pandas as pd
import os

from services.reprocess_service import (
    get_pending_requests
)

from services.article_storage_service import (
    get_article_record
)

from services.field_regeneration_service import (
    regenerate_fields
)

from services.reprocess_service import (
    mark_request_completed
)

def process_reprocessing_requests():

    print(
        "\nReprocessing Engine Started"
    )

    pending_requests = (
        get_pending_requests()
    )

    print(
        f"\nPending Requests: "
        f"{len(pending_requests)}"
    )

    for request in pending_requests:

        request_id = request[0]
        file_name = request[1]

        output_file_name = (
            file_name.replace(
                ".xlsx",
                "_output.xlsx"
            )
        )

        output_file_path = os.path.join(
            "Output",
            output_file_name
        )

        print("\nRequest Found:")

        print(request)

        print(
            f"\nLooking For File:\n"
            f"{output_file_path}"
        )
        
        print(
            f"\nFile Exists: "
            f"{os.path.exists(output_file_path)}"
        )
        
        if os.path.exists(
            output_file_path
        ):

            print(
                "\nOutput File Found"
            )

            df = pd.read_excel(
                output_file_path
            )

            print(
                f"Rows Found: "
                f"{len(df)}"
            )
            row_number = request[2]
            print(
                f"\nTarget Row:"
                f"{row_number}"
            )
            article_record = get_article_record(
                file_name,
                row_number
            )
            if article_record:
                print(
                    "\nArticle Record Found"
                )
                print(
                    f"URL: {article_record[3]}"
                )
                article_text = article_record[4]
                print(
                    f"\nArticle length: "
                    f"{len(article_text)}"
                )
                override_prompt = request[3]
                fields_to_regenerate = request[6]
                print(
                    f"\nFields To Regenerate: "
                    f"{fields_to_regenerate}"
                )
                print(
                    f"\nOverride Prompt: "
                    f"{override_prompt}"
                )
                result = regenerate_fields(
                    article_text,
                    fields_to_regenerate,
                    override_prompt
                )
                print(
                    f"\nRegeneration Result: "
                )
                print(result)
                
                excel_row_index = (
                    row_number - 1
                )

                field_mapping = {
                    "headline": "ESGHeadline",
                    "summary": "ESGSummary",
                    "esg_impact": "ESGImpact"
                }

                for json_field, excel_column in field_mapping.items():

                    if json_field in result:

                        df.loc[
                            excel_row_index,
                            excel_column
                        ] = result[json_field]

                        print(
                            f"\nUpdated {excel_column}"
                        )
                
                output_file_name = (
                    file_name.replace(
                        ".xlsx",
                        "_output.xlsx"
                    )
                )

                output_file_path = os.path.join(
                    "Output",
                    output_file_name
                )

                df.to_excel(
                    output_file_path,
                    index=False
                )

                print(
                    f"\nOutput File Created:"
                )

                print(
                    output_file_path
                )

                mark_request_completed(
                    request_id
                )

                print(
                    f"\nRequest {request_id} Completed"
                )
        else:

            print(
                "\nOutput File Not Found"
            )