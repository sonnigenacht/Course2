from playwright.sync_api import Page # before adding Page object we have to import it, to get hints

DOCS_URL = "https://playwright.dev/python/docs/intro"


def test_page_has_get_started_link(page: Page): # here we get page object
    page.goto("https://playwright.dev/python") # visit page

    link = page.get_by_role("link", name="GET STARTED") # locate button "Get started"
    link.click()

    assert page.url == DOCS_URL