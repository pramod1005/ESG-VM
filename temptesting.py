from services.playwright_service import download_pdf_with_playwright

pdf = download_pdf_with_playwright(
    "https://media-myp.todayir.com/2025070319152718195159_en.pdf"
)

print(pdf)