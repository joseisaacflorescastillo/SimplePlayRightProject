import re
from playwright.sync_api import Page, expect


def test_google_home(page: Page):
    page.goto("https://www.google.com", wait_until="domcontentloaded")
    expect(page).to_have_title(re.compile("Google", re.IGNORECASE))


def test_ejemplo_com(page: Page):
    page.goto("https://example.com")
    expect(page.get_by_role("heading", name="Example Domain")).to_be_visible()


def test_python_org(page: Page):
    page.goto("https://www.python.org", wait_until="domcontentloaded")
    expect(page).to_have_title(re.compile("Python", re.IGNORECASE))