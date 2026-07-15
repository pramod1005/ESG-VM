from services.article_service import extract_article

url = "https://thakral.listedcompany.com/newsroom/20260430_182220_AWI_3VU6GIT84EIPGOI0.1.pdf"

article = extract_article(url)

print(article)