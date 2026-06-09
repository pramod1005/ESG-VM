import trafilatura


def extract_article(url):

    downloaded = trafilatura.fetch_url(url)

    if not downloaded:
        return None

    article_text = trafilatura.extract(downloaded)

    return article_text