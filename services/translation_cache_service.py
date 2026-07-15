_translation_cache = {}


def get_cached_translation(article_text):
    return _translation_cache.get(article_text)


def save_translation(article_text, translated_text):
    _translation_cache[article_text] = translated_text


def clear_translation_cache():
    _translation_cache.clear()