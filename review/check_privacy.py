"""Run with Playwright installed and the site served on localhost."""
import json
import sys
from uuid import uuid4

from playwright.sync_api import sync_playwright

url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:4173/"
phrase = f"Вымышленный фонарь {uuid4().hex} <пример>\n  две строки  "

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
    page = browser.new_page()
    requests = []
    page.on("request", lambda request: requests.append(request.url))
    page.goto(url, wait_until="networkidle")
    page.get_by_role("link", name="Посмотреть, как это работает").click()
    page.locator("[data-action=preview]").click()
    page.locator("[data-action=edit]").click()
    before = len(requests)
    page.locator("textarea").fill("  \n ")
    assert page.locator("[data-action=save]").is_disabled()
    page.locator("textarea").fill(phrase)
    page.locator("[data-action=save]").click()
    assert page.locator("#preview-text").inner_text() == phrase
    assert page.locator("#preview .audience").is_visible()
    assert page.locator("#card").is_hidden()
    page.locator("[data-action=confirm]").click()
    assert page.locator("#card-text").inner_text() == phrase
    assert phrase.split()[2] not in page.url
    stores = page.evaluate("""async () => ({
        localStorage: localStorage.length, sessionStorage: sessionStorage.length,
        databases: (await indexedDB.databases()).length,
        caches: (await caches.keys()).length,
        serviceWorkers: (await navigator.serviceWorker.getRegistrations()).length
    })""")
    assert not any(stores.values()) and not page.context.cookies()
    page.locator("[data-action=reset]").click()
    assert phrase.split()[2] not in page.content()
    assert page.locator("textarea").input_value() == ""
    page.wait_for_timeout(500)
    assert len(requests) == before
    page.reload()
    assert page.locator("#conversation").is_visible()
    assert page.locator("textarea").input_value() == ""
    print(json.dumps(dict(browser=browser.version, edit_through_reset_requests=0,
                          page_requests=requests, storage_entries=stores,
                          cookie_count=0, exact_match=True), indent=2))
