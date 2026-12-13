from playwright.sync_api import sync_playwright
def test_browser():
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            page=b.new_page()
            page.goto("http://127.0.0.1:8000")
            page.locator("#refresh").click()
            page.locator("#result").get_by_text("approved",exact=False).wait_for()
        finally:b.close()
