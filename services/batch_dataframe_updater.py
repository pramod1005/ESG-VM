import re


def update_dataframe_from_results(
    df,
    results
):

    for result in results:

        custom_id = result[
            "custom_id"
        ]

        match = re.search(
            r"_row_(\d+)$",
            custom_id
        )

        if not match:

            print(
                f"Invalid Custom ID: "
                f"{custom_id}"
            )

            continue

        row_number = int(
            match.group(1)
        )

        row_index = (
            row_number - 1
        )

        if row_index >= len(df):

            print(
                f"skipping Row {row_number}"
                f"Not present in excel"
            )

            continue

        df.at[
            row_index,
            "ESGHeadline"
        ] = result[
            "headline"
        ]

        df.at[
            row_index,
            "ESGSummary"
        ] = result[
            "summary"
        ]

        df.at[
            row_index,
            "ESGImpact"
        ] = result[
            "esg_impact"
        ]

        if "AIdoneBy" in df.columns:

            df.at[
                row_index,
                "AIdoneBy"
            ] = (
                "Gemini-2.5-Flash-Batch"
            )

    return df