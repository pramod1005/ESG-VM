from services.playwright_service import download_pdf_with_playwright

path = download_pdf_with_playwright(
    "https://thakral.listedcompany.com/newsroom/20260430_182220_AWI_3VU6GIT84EIPGOI0.1.pdf"
)

print(path)