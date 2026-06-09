import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from services.article_service import extract_article

url = input("Enter URL: ")

article = extract_article(url)

print(article)