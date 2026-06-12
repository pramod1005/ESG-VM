import os

MAX_BATCH_TOKENS = int(
    os.getenv(
        "MAX_BATCH_TOKENS",
        "1000000"
    )
)


def build_batches(
    articles
):

    batches = []

    current_batch = []

    current_batch_tokens = 0

    batch_number = 1

    for article in articles:

        article_tokens = article[
            "token_count"
        ]

        if (
            article_tokens
            >
            MAX_BATCH_TOKENS
        ):

            raise Exception(
                f"Article Row "
                f"{article['row_number']} "
                f"requires "
                f"{article_tokens} tokens "
                f"which exceeds the batch limit "
                f"of {MAX_BATCH_TOKENS}"
            )

        if (
            current_batch_tokens
            +
            article_tokens
            >
            MAX_BATCH_TOKENS
        ):

            batches.append(
                {
                    "batch_number":
                    batch_number,

                    "total_tokens":
                    current_batch_tokens,

                    "article_count":
                    len(
                        current_batch
                    ),

                    "articles":
                    current_batch
                }
            )

            print(
                f"\nBatch "
                f"{batch_number} "
                f"Created"
            )

            print(
                f"Articles : "
                f"{len(current_batch)}"
            )

            print(
                f"Tokens   : "
                f"{current_batch_tokens}"
            )

            batch_number += 1

            current_batch = []

            current_batch_tokens = 0

        current_batch.append(
            article
        )

        current_batch_tokens += (
            article_tokens
        )

    if current_batch:

        batches.append(
            {
                "batch_number":
                batch_number,

                "total_tokens":
                current_batch_tokens,

                "article_count":
                len(
                    current_batch
                ),

                "articles":
                current_batch
            }
        )

        print(
            f"\nBatch "
            f"{batch_number} "
            f"Created"
        )

        print(
            f"Articles : "
            f"{len(current_batch)}"
        )

        print(
            f"Tokens   : "
            f"{current_batch_tokens}"
        )

    print(
        f"\nTotal Batches Created: "
        f"{len(batches)}"
    )

    return batches