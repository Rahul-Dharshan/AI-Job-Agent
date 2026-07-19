from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://remoteok.com", wait_until="networkidle")

    print("Title:", page.title())

    print("URL:", page.url)

    page.screenshot(path="remoteok.png")

    print("Screenshot saved as remoteok.png")

    browser.close()