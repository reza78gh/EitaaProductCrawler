import os
from playwright.sync_api import sync_playwright


auth_file = "../auth.json"
if not os.path.exists(auth_file):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://web.eitaa.com/", timeout=60000)
        page.wait_for_selector("input.input-search-input", timeout=60000)
        context.storage_state(path=auth_file)