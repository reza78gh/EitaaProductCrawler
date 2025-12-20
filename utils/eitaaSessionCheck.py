import os
from playwright.sync_api import sync_playwright


def check():
    auth_file = "../auth.json"
    if not os.path.exists(auth_file):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://web.eitaa.com/", timeout=60000)
            phone_number = input('for login in eitaa enter your phone number: ')
            page.type('div.input-field-phone div.input-field-input', phone_number)
            page.click('button.btn-color-primary')
            page.wait_for_selector("input.input-field-input", timeout=60000)
            login_code = input('enter login code(sent to eitaa account): ')
            page.type('input.input-field-input', login_code)
            page.wait_for_selector("input.input-search-input", timeout=600000)
            context.storage_state(path=auth_file)