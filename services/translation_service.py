import time

from deep_translator import GoogleTranslator


MAX_RETRIES = 3

INITIAL_DELAY = 30


def translate_to_english(article_text):

    delay = INITIAL_DELAY

    for attempt in range(
        1,
        MAX_RETRIES + 1
    ):

        try:

            translated_text = (
                GoogleTranslator(
                    source="auto",
                    target="en"
                ).translate(
                    article_text
                )
            )

            if attempt > 1:

                print(
                    f"Translation succeeded on "
                    f"attempt {attempt}"
                )

            return translated_text

        except Exception as e:

            print(
                f"\nTranslation attempt "
                f"{attempt} failed:"
            )

            print(e)

            if attempt < MAX_RETRIES:

                print(
                    f"Waiting {delay} seconds "
                    f"before retry..."
                )

                time.sleep(
                    delay
                )

                delay *= 2

    print(
        f"\nTranslation failed after "
        f"{MAX_RETRIES} attempts."
    )

    return None