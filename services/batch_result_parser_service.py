import json


def parse_batch_output(
    output_file_path
):

    results = []
    
    failed_requests = []
    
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

            try:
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
            except (KeyError, IndexError, TypeError):
                results.append(
                    {
                        "custom_id": custom_id,
                        "headline": "Batch Response Error",
                        "summary": "No valid candidate was returned by Gemini.",
                        "esg_impact": "Not Available"
                    }
                )
                failed_requests.append(
                    {
                        "custom_id": custom_id,
                        "response_text": ""
                    }
                )
                continue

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

            # Fix double braces automatically
            while response_text.startswith("{{"):
                response_text = response_text[1:]

            while response_text.endswith("}}"):
                response_text = response_text[:-1]
                
            # Extract JSON block in case model adds conversational text
            start = response_text.find("{")
            end = response_text.rfind("}")

            if start != -1 and end != -1:
                response_text = response_text[start:end + 1]

            try:

                esg_data = json.loads(
                    response_text
                )

            except Exception:

                try:

                    fixed = (
                        response_text
                        .replace(
                            "\r",
                            ""
                        )
                        .replace(
                            "\t",
                            " "
                        )
                        .strip()
                    )

                    esg_data = json.loads(
                        fixed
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
                    
                    # Return a placeholder result instead of dropping the row entirely
                    results.append(
                        {
                            "custom_id": custom_id,
                            "headline": "JSON Parsing Failed",
                            "summary": (
                                f"Model returned invalid JSON.\n"
                                f"Parser Error: {e}\n\n"
                                f"{response_text[:1000]}"
                            ),
                            "esg_impact": "Not Available"
                        }
                    )

                    # --- ADDED: Collect the failed request for retry ---
                    failed_requests.append(
                        {
                            "custom_id": custom_id,
                            "response_text": response_text
                        }
                    )
                    # ---------------------------------------------------

                    continue

            # Ensure the parsed JSON is actually a dictionary before calling .get()
            if not isinstance(esg_data, dict):
                results.append(
                    {
                        "custom_id": custom_id,
                        "headline": "Invalid JSON Structure",
                        "summary": "Gemini returned a JSON array instead of an object.",
                        "esg_impact": "Not Available"
                    }
                )
                failed_requests.append(
                    {
                        "custom_id": custom_id,
                        "response_text": response_text
                    }
                )
                
                continue

            # Validate the required fields
            headline = esg_data.get(
                "headline",
                ""
            )
            
            summary = esg_data.get(
                "summary",
                ""
            )
            
            impact = esg_data.get(
                "esg_impact",
                ""
            )

            if not isinstance(headline, str):
                headline = str(headline)

            if not isinstance(summary, str):
                summary = str(summary)

            if not isinstance(impact, str):
                impact = str(impact)

            results.append(
                {
                    "custom_id":
                    custom_id,

                    "headline":
                    headline,

                    "summary":
                    summary,

                    "esg_impact":
                    impact
                }
            )

    return(
        results, 
        failed_requests
    )