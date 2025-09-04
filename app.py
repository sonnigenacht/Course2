from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    # launch browser
    browser = playwright.chromium.launch(headless=False, slow_mo=1000) # to show graphical interface of the browser
    # slow mo slow downs our execution
    # create a new page
    page = browser.new_page()
    # visit playwright website
    page.goto("https://playwright.dev/python") # initial website to visit
   # to check page object we go to devtools and fuck around there
   # Locate a link element with "Docs" text - LOCATOR!!!
    docs_button = page.get_by_role('link', name="Docs") # this method allows to select elements by its roles
    docs_button.click()
    
    # GET THE URL
    print("Docs:", page.url)
    browser.close()
    