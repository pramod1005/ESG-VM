from services.batch_processor_service import (
    wait_for_batch_completion
)

from services.batch_download_service import (
    download_batch_output
)

from services.batch_result_parser_service import (
    parse_batch_output
)


def process_completed_batch(
    batch_id
):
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

    return results