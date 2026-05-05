import os
import re

import pytest
from playwright.sync_api import Browser, Page, expect, sync_playwright

from pages.home_page import HomePage
from pages.profile_page import ProfilePage


BASE_URL = os.getenv("BASE_URL", "https://sheguidesme.com")


def _dismiss_onesignal_later(page: Page) -> None:
    try:
        page.get_by_role("button", name="Later").click(timeout=2500)
    except Exception:
        pass


@pytest.fixture
def my_profile_page(page: Page) -> Page:
    """Logged-in session on ``/profile/me`` (ABC create-post feed)."""
    email = os.getenv("TEST_EMAIL", "testshe@yopmail.com")
    password = os.getenv("TEST_PASSWORD", "Password@123")
    home = HomePage(page).open()
    home.open_login().login(email, password)
    ProfilePage(page).expect_on_profile()
    _dismiss_onesignal_later(page)
    page.goto("/profile/me")
    expect(page).to_have_url(re.compile(r".*/profile/me/?$", re.I))
    return page


@pytest.fixture
def post_feed_page(page: Page) -> Page:
    """After login (profile), open the ABC post feed via the sheguidesme logo (home ``/``)."""
    email = os.getenv("TEST_EMAIL", "testshe@yopmail.com")
    password = os.getenv("TEST_PASSWORD", "Password@123")
    home = HomePage(page).open()
    home.open_login().login(email, password)
    ProfilePage(page).expect_on_profile()
    _dismiss_onesignal_later(page)
    page.get_by_role("link", name="sheguidesme").click()
    expect(page).to_have_url(re.compile(r"https?://[^/]+/?$"))
    loading = page.get_by_text("Loading more...")
    if loading.count() > 0:
        loading.first.wait_for(state="hidden", timeout=60_000)
    return page


@pytest.fixture
def chat_thread_page(post_feed_page: Page) -> Page:
    """Opens the first conversation from the My Chats list."""
    page = post_feed_page
    page.get_by_text("Tap to open chat").first.click()
    expect(page).to_have_url(re.compile(r".*/profile/chats/\\d+(?:/)?$", re.I))
    return page


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser: Browser) -> Page:
    context = browser.new_context(base_url=BASE_URL)
    page = context.new_page()
    yield page
    context.close()

