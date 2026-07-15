from services.esg_generation_service import (
    generate_esg
)


def retry_failed_results(
    failed_requests,
    article_lookup
):

    retried_results = []

    print(
        f"\nRetrying "
        f"{len(failed_requests)} "
        f"failed requests..."
    )

    for failed in failed_requests:

        custom_id = failed[
            "custom_id"
        ]

        if custom_id not in article_lookup:

            continue

        article = article_lookup[
            custom_id
        ]

        article_text = article[
            "article_text"
        ]

        try:

            esg = generate_esg(
                article_text
            )

            retried_results.append(
                {
                    "custom_id":
                    custom_id,

                    "headline":
                    esg.get(
                        "headline",
                        ""
                    ),

                    "summary":
                    esg.get(
                        "summary",
                        ""
                    ),

                    "esg_impact":
                    esg.get(
                        "esg_impact",
                        ""
                    )
                }
            )

            print(
                f"Retry Success : "
                f"{custom_id}"
            )

        except Exception as e:

            print(
                f"Retry Failed : "
                f"{custom_id}"
            )

            print(e)

    return retried_results