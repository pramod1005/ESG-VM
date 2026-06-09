import os


def create_output_file(
    dataframe,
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

    dataframe.to_excel(
        output_file_path,
        index=False
    )

    return output_file_path