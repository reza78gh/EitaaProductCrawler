from playwright.sync_api import sync_playwright
import requests
from bs4 import BeautifulSoup
import os

from utils import python_redis


def search_channels(title):
    from time import sleep
    auth_file = "../auth.json"
    if not os.path.exists(auth_file):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://web.eitaa.com/", timeout=60000)
            page.wait_for_selector("input.input-search-input", timeout=60000)
            context.storage_state(path=auth_file)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        if os.path.exists(auth_file):
            context = browser.new_context(storage_state=auth_file)
        else:
            context = browser.new_context()
        page = context.new_page()
        page.goto("https://web.eitaa.com/", timeout=60000)

        page.wait_for_selector("input.input-search-input", timeout=60000)
        page.click('input.input-search-input')
        # sleep(0.5)
        page.type('input.input-search-input', "#" + title)
        page.click(
            "#search-container > div.search-super-tabs-scrollable.menu-horizontal-scrollable.sticky > div > nav > div:nth-child(5)")
        page.wait_for_selector('ul.chatlist[data-autonomous="1"] li.rp.chatlist-chat', timeout=60000)
        channels = page.query_selector_all('ul.chatlist[data-autonomous="1"] li.rp.chatlist-chat')
        for channel in channels:
            sleep(1)
            channel.click()
            python_redis.push_channel(page.url.split('@')[1])
        print(len(channels), 'channels extracted from title ', title)


def crawl_channel(channel_id):
    r = requests.get(f"https://eitaa.com/{channel_id}")
    soup = BeautifulSoup(r.text, 'html.parser')
    while True:
        pure_messages = soup.find_all('div', attrs={'class': 'etme_widget_message_bubble'})
        if not pure_messages:
            break
        for message in reversed(pure_messages):
            message_text = message.find('div', attrs={'class': 'etme_widget_message_text'})
            if not message_text or message_text.get_text:
                continue
            image_link = message.find('a', attrs={'class': 'etme_widget_message_photo_wrap'})

            image_url = ""
            if image_link:
                image_link = image_link['style']

                import re
                url_match = re.search(r"url\('([^']+)'\)", image_link)
                if url_match:
                    image_url = url_match.group(1)
                else:
                    print("Image URL not found")
            python_redis.push_post({
                'image_link': f"https://eitaa.com/{image_url}" if image_url else None,
                'text': message_text.get_text(separator="\n", strip=True),
            })

        next_page = soup.find('a', attrs={'class': 'eme_messages_more'})
        if not next_page:
            break
        r = requests.get("https://eitaa.com" + next_page['href'])
        soup = BeautifulSoup(r.text, 'html.parser')


def get_description(channel_id):
    r = requests.get(f"https://eitaa.com/{channel_id}")
    soup = BeautifulSoup(r.text, 'html.parser')
    description = soup.find('div', attrs={'class': 'etme_channel_info_description'})
    if not description:
        return None
    return description.text.replace('\\u200c', ' ')


def get_latest_messages(channel_id):
    r = requests.get(f"https://eitaa.com/{channel_id}")
    soup = BeautifulSoup(r.text, 'html.parser')
    pure_messages = soup.find_all('div', attrs={'class': 'etme_widget_message_bubble'})
    messages = []
    if not pure_messages:
        return messages
    for message in reversed(pure_messages):
        message_text = message.find('div', attrs={'class': 'etme_widget_message_text'})
        if not message_text:
            continue

        messages.append({
            'text': message_text.get_text(separator="\n", strip=True),
        })
        if len(messages) == 2:
            break

    return messages
