import os
import requests
from playwright.sync_api import sync_playwright

URL = "https://thakral.listedcompany.com/newsroom/20260430_182220_AWI_3VU6GIT84EIPGOI0.1.pdf"


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/138.0.0.0 Safari/537.36"
    ),
    "Accept": "application/pdf,*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.google.com/"
}


print("=" * 80)
print("REQUESTS TEST")
print("=" * 80)

try:

    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=60,
        allow_redirects=True
    )

    print("Status Code :", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("Content-Length:", response.headers.get("Content-Length"))
    print("Final URL:", response.url)


except Exception as e:
    print(e)


print("\n")
print("=" * 80)
print("PLAYWRIGHT TEST")
print("=" * 80)

try:

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False
        )

        context = browser.new_context(
            ignore_https_errors=True,
            user_agent=HEADERS["User-Agent"]
        )

        page = context.new_page()

        print("Opening page...")
        
        page.on(
            "request",
            lambda r: print(
            "REQUEST:",
            r.method,
            r.url
        )
    )

        page.on(
            "response",
            lambda r: print(
            "RESPONSE:",
            r.status,
            r.url,
            r.headers.get("content-type")
        )
    )

        page.on(
            "requestfinished",
            lambda r: print(
            "FINISHED:",
            r.url
            )
        )

        page.goto(
            URL,
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("Waiting 8 seconds for AWS WAF JS...")

        page.wait_for_timeout(8000)
        
        print(page.evaluate("""
                            () => {
                                return {
                                    href: window.location.href,
                                    contentType: document.contentType,
                                    embeds: document.getElementsByTagName("embed").length,
                                    objects: document.getElementsByTagName("object").length,
                                    iframes: document.getElementsByTagName("iframe").length,
                                    body: document.body.innerHTML
                                        }
                                    }
                            """))
        
        print("Current URL:", page.url)
        print("Title:", page.title())

        print(page.evaluate("document.contentType"))
        
        print(page.evaluate("document.readyState"))
        
        

        print("\nCurrent URL:")
        print(page.url)

        print("\nTitle:")
        print(page.title())

        html = page.content()

        if "gokuProps" in html:
            print("\nAWS WAF Challenge STILL PRESENT")
        else:
            print("\nAWS WAF Challenge Cleared")

        print("\nReloading page...")

        page.reload(wait_until="domcontentloaded")

        page.wait_for_timeout(3000)

        print("\nFinal URL:")
        print(page.url)

        print("\nFinal Title:")
        print(page.title())

        html = page.content()

        print("\nFirst 500 characters:\n")
        print(html[:500])

        browser.close()

except Exception as e:
    print(e)