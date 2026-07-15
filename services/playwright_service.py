from playwright.sync_api import sync_playwright


import trafilatura

import random 

import tempfile


def extract_with_playwright(url):

    try:

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-dev-shm-usage",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--disable-blink-features=AutomationControlled"
                ]
            )

            context = browser.new_context(
                ignore_https_errors=True,
                
                user_agent=(
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/138.0.0.0 Safari/537.36"
                ),
                viewport={
                    "width": 1920,
                    "height": 1080
                }, # <-- ADDED MISSING COMMA HERE
                
                locale="en-US",
                
                timezone_id="America/New_York",
                
                extra_http_headers={
                    "Accept-Language": "en-US,en;q=0.9",
                    "Upgrade-Insecure-Requests": "1"
                }
                
            )

            page = context.new_page()
            

            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            try:
                page.wait_for_load_state(
                    "networkidle",
                    timeout=5000
                )
            except Exception:
                pass
            
            try:
                page.wait_for_selector(
                    "article",
                    timeout=5000
                )
            except:
                pass
                
                
            page.mouse.move(300, 200)
            page.wait_for_timeout(500)
            page.mouse.wheel(0, 600)
            page.wait_for_timeout(700)
            page.mouse.wheel(0, -200)
            

            cookie_buttons = [
                "Accept",
                "Accept All",
                "Accept all",
                "Agree",
                "I Agree",
                "OK",
                "Allow",
                "Allow All",
                "Accept Cookies",
                "Continue",
                "Got it",
                "I Understand",
                "Yes, I agree",
                "Yes, I accept",
                "Accept and Close",
                "Accept and Continue",
                "Accept All Cookies",
                "Accept Cookies and Close",
                "Accept Cookies and Continue",
                "Accept Cookies and Proceed",
                "Accept Cookies and Start",
                "Accept Cookies and Use Site",
                "Accept Cookies and Visit Site",
                "Accept Cookies to Continue",
                "Accept Cookies to Proceed",
                "Accept Cookies to Start",
                "Accept Cookies to Use Site",
                "Accept Cookies to Visit Site",
                "Accept Cookies Now",
                "Accept Cookies Please",
                "Accept Cookies Today",
                "Accept Cookies to Access Site",
                "Accept Cookies to Access Content",
                "Accept Cookies to Access Website",
                "Accept Cookies to Access Webpage",
                "Accept Cookies to Access Page",
                "Accept Cookies to Access Article",
                "Accept Cookies to Access News",
                "Accept Cookies to Access Blog",
                "Accept Cookies to Access Forum",
                "Accept Cookies to Access Community",
                "Accept Cookies to Access Platform",
                "Accept Cookies to Access Service",
                "Accept Cookies to Access Application",
                "Accept Cookies to Access Tool",
                "Accept Cookies to Access Feature",
                "Accept Cookies to Access Functionality",
                "Accept Cookies to Access Resources",
                "Accept Cookies to Access Information",
                "Accept Cookies to Access Data",
                "Accept Cookies to Access Content and Services",
                "Accept Cookies to Access Content and Features",
                "Accept Cookies to Access Content and Functionality",
                "Accept Cookies to Access Content and Resources",
                "Accept Cookies to Access Content and Information",
                "Accept Cookies to Access Content and Data",
                "Accept Cookies to Access Content and Services and Features",
                "Accept Cookies to Access Content and Services and Functionality",
                "Accept Cookies to Access Content and Services and Resources",
                "Accept Cookies to Access Content and Services and Information",
                "Accept Cookies to Access Content and Services and Data",
                "Accept Cookies to Access Content and Features and Functionality",
                "Accept Cookies to Access Content and Features and Resources",
                "Accept Cookies to Access Content and Features and Information",
                "Accept Cookies to Access Content and Features and Data",
                "Accept Cookies to Access Content and Functionality and Resources",
                "Accept Cookies to Access Content and Functionality and Information",
                "Accept Cookies to Access Content and Functionality and Data",
                "Accept Cookies to Access Content and Resources and Information",
                "Accept Cookies to Access Content and Resources and Data",
                "Accept Cookies to Access Content and Information and Data",
                "Accept Cookies to Access Services and Features",
                "Accept Cookies to Access Services and Functionality",
                "Accept Cookies to Access Services and Resources",
                "Accept Cookies to Access Services and Information",
                "Accept Cookies to Access Services and Data",
                "Accept Cookies to Access Features and Functionality",
                "Accept Cookies to Access Features and Resources"
            ]

            for button in cookie_buttons:

                try:

                    page.get_by_text(
                        button,
                        exact=False
                    ).click(
                        timeout=2000
                    )

                    print(
                        f"Clicked Cookie Button: {button}"
                    )

                    page.wait_for_timeout(
                        random.randint(1500, 3500)
                    )

                    break

                except Exception:
                    pass

            page.wait_for_timeout(
                random.randint(1500, 3500)
            )

            html = page.content()

            context.close()
            browser.close()
            
            if "Incapsula Incident ID" in html:
                print("Website blocked the request.")
                return None
            
            if "Request unsuccessful" in html:
                print("Website blocked the request.")
                return None
            
            
            article = trafilatura.extract(
                html
            )

            if article:

                print("Playwright Success")
                return article

            print("Playwright Extraction Failed")
            return None

    except Exception as e:

        print(f"Playwright Failed : {e}")
        return None
    

def download_pdf_with_playwright(url):

    try:

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-dev-shm-usage",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--disable-blink-features=AutomationControlled"
                ]
            )

            context = browser.new_context(

                ignore_https_errors=True,

                user_agent=(
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/138.0.0.0 Safari/537.36"
                ),

                viewport={
                    "width": 1920,
                    "height": 1080
                },

                locale="en-US",

                timezone_id="America/New_York",

                extra_http_headers={
                    "Accept-Language": "en-US,en;q=0.9",
                    "Upgrade-Insecure-Requests": "1"
                }

            )

            print("Fetching PDF using Playwright...")

            response = context.request.get(
                url,
                timeout=60000
            )

            if not response.ok:

                print(
                    f"HTTP Status : {response.status}"
                )

                browser.close()

                return None

            pdf_bytes = response.body()

            temp_file = tempfile.NamedTemporaryFile(
                suffix=".pdf",
                delete=False
            )

            temp_file.write(pdf_bytes)

            temp_file.close()

            browser.close()

            print(
                f"PDF Saved : {temp_file.name}"
            )

            return temp_file.name

    except Exception as e:

        print(
            f"Playwright PDF Download Failed : {e}"
        )

        return None