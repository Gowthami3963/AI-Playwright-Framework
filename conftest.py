import os
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright
from config import BROWSER_CHANNEL, HEADLESS, SCREENSHOT_DIR

@pytest.fixture
def page(request):
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, os.getenv('PLAYWRIGHT_BROWSER', 'chromium'))
        browser = browser_type.launch(channel=BROWSER_CHANNEL, headless=HEADLESS)
        context = browser.new_context()
        page = context.new_page()
        request.node._test_page = page
        yield page
        context.close()
        browser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = yield
    report = result.get_result()
    if report.when == 'call' and report.failed:
        page = getattr(item, '_test_page', None)
        if page:
            output = Path(SCREENSHOT_DIR)
            output.mkdir(parents=True, exist_ok=True)
            image = output / f'{item.name}.png'
            page.screenshot(path=str(image), full_page=True)
            import allure
            allure.attach.file(str(image), name=f'{item.name} failure', attachment_type=allure.attachment_type.PNG)
