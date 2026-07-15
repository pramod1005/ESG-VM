import requests
import trafilatura
from bs4 import BeautifulSoup
from services.playwright_service import (
    extract_with_playwright
)
from services.pdf_service import extract_pdf
import traceback


# --- IMPROVEMENT 1, 2 & 3: Robust Headers ---
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/138.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "application/pdf,*/*",
    "Referer": "https://www.google.com/",
    "Upgrade-Insecure-Requests": "1",
    "Connection": "keep-alive"
}
# --------------------------------------------


def extract_article(url):

    print(f"\nFetching: {url}")
    
    try:
        
        is_pdf = url.lower().endswith(".pdf")
        
        if not is_pdf:
            
            response = requests.head(
                url,
                headers=HEADERS,
                allow_redirects=True,
                timeout=15
            )
            
            content_type = response.headers.get(
                "Content-Type",
                ""
            ).lower()
            
            is_pdf = "application/pdf" in content_type
            
        
        if is_pdf:
            print("PDF Detected")
            
            article = extract_pdf(url)
            
            if article:
                
                print("PDF Extraction Success")
                
                return article 
            
            print("Requests PDF Extraction Failed")
            print("Trying Playwright PDF...")
            
            
    except Exception as e:
        print(f"PDF Detection Failed : {e}")
        traceback.print_exc()
        
        
                

    # -----------------------------
    # Method 1 : Trafilatura
    # -----------------------------
    downloaded = trafilatura.fetch_url(url)

    if downloaded:

        article = trafilatura.extract(downloaded)

        if article:

            print("Trafilatura Success")

            return article

    print("Trafilatura Failed")

    # -----------------------------
    # Method 2 : Requests + Trafilatura
    # -----------------------------
    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=30
        )

        if response.status_code == 200:

            article = trafilatura.extract(
                response.text
            )

            if article:

                print("Requests + Trafilatura Success")

                return article

        else:

            print(
                f"HTTP Status : "
                f"{response.status_code}"
            )

    except Exception as e:

        print(
            f"Requests Failed : "
            f"{e}"
        )

    # -----------------------------
    # Method 3 : BeautifulSoup
    # -----------------------------
    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=30
        )

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        paragraphs = soup.find_all("p")

        article = "\n".join(
            p.get_text(
                strip=True
            )
            for p in paragraphs
        )

        if len(article) > 300:

            print(
                "BeautifulSoup Success"
            )

            return article

    except Exception as e:

        print(
            f"BeautifulSoup Failed : "
            f"{e}"
        )

        # -----------------------------
    # Method 4 : Playwright
    # -----------------------------
    print(
        "Trying Playwright..."
    )

    article = extract_with_playwright(
        url
    )

    if article:

        return article

    print(
        "All Extraction Methods Failed"
    )

    return None