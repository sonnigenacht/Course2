from playwright.sync_api import *

def test_page_has_docs_link(
    playwright: Playwright,
    browser: Browser,
    browser_type: BrowserType,
    browser_name: str,
    browser_channel: str, # those are browser specifications
    is_firefox: bool,
    is_chromium: bool,
):
    page = browser.new_page()
    if browser_type == playwright.chromium:
        pass # chromium specific code
    elif browser_type == playwright.firefox:
        pass # firefox specific code
    
    page.goto("http://playwright.dev/python")