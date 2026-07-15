import fitz
import requests
import tempfile
import traceback
import os 

from services.playwright_service import (
     download_pdf_with_playwright
)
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

def extract_pdf(url):

    try:
        
        session = requests.Session()
        session.headers.update(HEADERS)
        response = session.get(
            url,
            stream=True,
            timeout=60,
            allow_redirects=True
        )
        
        print("Status:", response.status_code)
        print("Content-Type:", response.headers.get("Content-Type"))
        print("Server:", response.headers.get("Server"))
        
        
        response.raise_for_status()

        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temp_file:

            # Download the file in chunks to optimize memory
            for chunk in response.iter_content(8192):
                if chunk:
                    temp_file.write(chunk)

            pdf_path = temp_file.name

        doc = fitz.open(pdf_path)

        # Collect text parts in a list to avoid slow string concatenation
        text_parts = []

        for page in doc:

            page_text = page.get_text()

            if page_text.strip():
                text_parts.append(page_text)

        text = "\n".join(text_parts)
        
        print(f"Pages: {len(doc)}");
        print(f"Characters Extracted: {len(text)}")

        doc.close()
        
        os.remove(pdf_path)

        return text.strip()

    except Exception as e:

        print(f"Requests PDF Extraction Failed : {e}")
        
        traceback.print_exc()
        
        print("Trying PlayWright PDF Download...")
        
        pdf_path = download_pdf_with_playwright(url)
        
        if pdf_path is None:
            return None

        
        doc = fitz.open(pdf_path)
        
        text_parts = []
        
        for page in doc:
            page_text = page.get_text()
            
            if page_text.strip():
                text_parts.append(page_text)
        
        text = "\n".join(text_parts)
        
        print(f"Pages: {len(doc)}");
        print(f"Characters Extracted: {len(text)}")
        
        doc.close()
        
        os.remove(pdf_path)
        
        return text.strip()
    
        