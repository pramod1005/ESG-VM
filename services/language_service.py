from langdetect import detect


def detect_language(article_text):

    try:
        language = detect(article_text)

        return language

    except Exception:

        return "unknown"