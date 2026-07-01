from playwright.sync_api import sync_playwright

import trafilatura


def extract_with_playwright(
    url
):

    try:

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=True
            )

            page = browser.new_page()

            page.goto(
                url,
                wait_until="networkidle",
                timeout=60000
            )
            
            cookie_buttons = [
                "Accept",
                "Accept All",
                "Agree",
                "I Agree",
                "OK",
                "Allow",
                "Accept Cookies"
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
                        2000
                    )

                    break

                except:

                    pass
            
            page.wait_for_timeout(
                5000
            )

            html = page.content()

            browser.close()

            article = trafilatura.extract(
                html
            )

            if article:

                print(
                    "Playwright Success"
                )

                return article

            print(
                "Playwright Extraction Failed"
            )

            return None

    except Exception as e:

        print(
            f"Playwright Failed : {e}"
        )

        return None