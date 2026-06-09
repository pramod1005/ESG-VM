from deep_translator import GoogleTranslator


def translate_to_english(article_text):

    try:

        translated_text = GoogleTranslator(
            source="auto",
            target="en"
        ).translate(article_text)

        return translated_text

    except Exception as e:

        print(
            f"Translation Error: {e}"
        )

        return None