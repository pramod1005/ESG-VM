from services.article_service import extract_article


def process_article(url):

    article_text = extract_article(url)

    if not article_text:
        return None

    return article_text