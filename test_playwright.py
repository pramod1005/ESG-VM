from services.playwright_service import (
    extract_with_playwright
)

url = "https://www.xella.com/en_US/news/for-mental-health-awareness-month-may"

article = extract_with_playwright(
    url
)

print(article)