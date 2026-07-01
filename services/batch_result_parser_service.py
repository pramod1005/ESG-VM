import json


def parse_batch_output(
    output_file_path
):

    results = []

    with open(
        output_file_path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            batch_record = json.loads(
                line
            )

            custom_id = (
                batch_record.get(
                    "custom_id"
                )
            )

            response_text = (
                batch_record[
                    "response"
                ][
                    "candidates"
                ][0][
                    "content"
                ][
                    "parts"
                ][0][
                    "text"
                ]
            )

            response_text = (
                response_text
                .replace(
                    "```json",
                    ""
                )
                .replace(
                    "```",
                    ""
                )
                .strip()
            )

            try:

                esg_data = json.loads(
                    response_text
                )

            except Exception as e:

                print(
                    "\n===================================="
                )

                print(
                    "JSON Parsing Failed"
                )

                print(
                    f"Custom ID : {custom_id}"
                )

                print(
                    "Model Response:"
                )

                print(
                    response_text
                )

                print(
                    f"\nError : {e}"
                )

                print(
                    "====================================\n"
                )

                continue

            results.append(
                {
                    "custom_id":
                    custom_id,

                    "headline":
                    esg_data.get(
                        "headline",
                        ""
                    ),

                    "summary":
                    esg_data.get(
                        "summary",
                        ""
                    ),

                    "esg_impact":
                    esg_data.get(
                        "esg_impact",
                        ""
                    )
                }
            )

    return results