import os
import shutil

from openpyxl import load_workbook


def create_output_file(
    dataframe,
    original_file_path,
    original_file_name,
    output_folder
):

    output_file_name = (
        original_file_name.replace(
            ".xlsx",
            "_output.xlsx"
        )
    )

    output_file_path = os.path.join(
        output_folder,
        output_file_name
    )

    # Copy original workbook
    shutil.copy2(
        original_file_path,
        output_file_path
    )

    # Open copied workbook
    workbook = load_workbook(
        output_file_path
    )

    worksheet = workbook.active

    # Read header row
    headers = {}

    for cell in worksheet[1]:
        headers[cell.value] = cell.column

    columns_to_update = [
        "ESGHeadline",
        "ESGSummary",
        "ESGImpact"
    ]

    if "AIdoneBy" in headers:
        columns_to_update.append(
            "AIdoneBy"
        )

    # Update only AI generated columns
    for row_index in range(len(dataframe)):

        excel_row = row_index + 2

        for column in columns_to_update:

            worksheet.cell(
                row=excel_row,
                column=headers[column]
            ).value = dataframe.at[
                row_index,
                column
            ]

    workbook.save(
        output_file_path
    )

    workbook.close()

    return output_file_path