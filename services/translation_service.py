import time

from deep_translator import GoogleTranslator

MAX_RETRIES = 3
INITIAL_DELAY = 30

MAX_TRANSLATION_CHARS = 4500


def split_text(text, max_chars=MAX_TRANSLATION_CHARS):

    if len(text) <= max_chars:
        return [text]

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + max_chars, len(text))

        if end < len(text):

            split = text.rfind("\n", start, end)

            if split == -1:
                split = text.rfind(" ", start, end)

            if split == -1:
                split = end

            end = split

        chunks.append(text[start:end].strip())

        start = end

    return chunks


def translate_to_english(article_text):

    chunks = split_text(article_text)

    translated_chunks = []

    for chunk in chunks:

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
                    ).translate(chunk)
                )

                translated_chunks.append(
                    translated_text
                )

                break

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

                    time.sleep(delay)

                    delay *= 2

                else:

                    return None

    return "\n".join(translated_chunks)