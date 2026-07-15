from collections import OrderedDict


def group_articles_by_excel(
    all_articles
):
    excel_groups = OrderedDict()

    for article in all_articles:

        processing_id = article[
            "processing_id"
        ]

        if processing_id not in excel_groups:

            excel_groups[
                processing_id
            ] = {
                "processing_id":
                processing_id,

                "file_name":
                article["file_name"],

                "articles":
                [],

                "total_tokens":
                0
            }

        excel_groups[
            processing_id
        ][
            "articles"
        ].append(
            article
        )

        excel_groups[
            processing_id
        ][
            "total_tokens"
        ] += article[
            "token_count"
        ]

    return list(
        excel_groups.values()
    )


def split_large_excel(
    excel_group,
    max_tokens
):

    parts = []

    current_articles = []

    current_tokens = 0

    for article in excel_group[
        "articles"
    ]:

        article_tokens = article[
            "token_count"
        ]
        
        if (
            current_tokens
            +
            article_tokens
            >
            max_tokens
        ):

            parts.append(
                {
                    "processing_id":
                    excel_group[
                        "processing_id"
                    ],

                    "file_name":
                    excel_group[
                        "file_name"
                    ],

                    "articles":
                    current_articles,

                    "total_tokens":
                    current_tokens
                }
            )

            current_articles = []

            current_tokens = 0

        current_articles.append(
            article
        )

        current_tokens += (
            article_tokens
        )

    if current_articles:

        parts.append(
            {
                "processing_id":
                excel_group[
                    "processing_id"
                ],

                "file_name":
                excel_group[
                    "file_name"
                ],

                "articles":
                current_articles,

                "total_tokens":
                current_tokens
            }
        )

    return parts


def build_global_batches(
    all_articles,
    max_tokens=1000000
):

    excel_groups = (
        group_articles_by_excel(
            all_articles
        )
    )

    batches = []

    current_batch = []

    current_batch_tokens = 0

    batch_number = 1

    for excel in excel_groups:

        excel_tokens = excel[
            "total_tokens"
        ]

        # Excel itself exceeds limit
        if excel_tokens > max_tokens:

            if current_batch:

                batches.append(
                    {
                        "batch_number":
                        batch_number,

                        "articles":
                        current_batch
                    }
                )

                batch_number += 1

                current_batch = []

                current_batch_tokens = 0

            split_parts = (
                split_large_excel(
                    excel,
                    max_tokens
                )
            )

            for part in split_parts:

                batches.append(
                    {
                        "batch_number":
                        batch_number,
                        
                        "processing_id":
                            part[
                                "processing_id"
                            ],
                        
                        "file_name":
                            part[
                                "file_name"
                            ],  
                        
                        "articles":
                        part[
                            "articles"
                        ]
                    }
                )

                batch_number += 1

            continue

        # Fits inside current batch
        if (
            current_batch_tokens
            +
            excel_tokens
            <=
            max_tokens
        ):

            current_batch.extend(
                excel[
                    "articles"
                ]
            )

            current_batch_tokens += (
                excel_tokens
            )

        else:

            batches.append(
                {
                    "batch_number":
                    batch_number,

                    "articles":
                    current_batch
                }
            )

            batch_number += 1

            current_batch = list(
                excel[
                    "articles"
                ]
            )

            current_batch_tokens = (
                excel_tokens
            )

    if current_batch:

        batches.append(
            {
                "batch_number":
                batch_number,

                "articles":
                current_batch
            }
        )

    return batches