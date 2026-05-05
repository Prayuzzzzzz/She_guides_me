from __future__ import annotations

import re
from playwright.sync_api import Locator, expect
from pages.base_page import BasePage
class LoginModal(BasePage):
    @property
    def container(self) -> Locator:
        # Scope all locators to the login modal to avoid strict-mode conflicts
        # with the registration form on the same page.
        return self.page.get_by_role("heading", name="Login").locator("..")

    def wait_for_visible(self) -> "LoginModal":
        expect(self.container).to_be_visible()
        return self

    def fill_email(self, email_or_phone: str) -> "LoginModal":
        self.container.get_by_placeholder("Email or Phone Number").fill(email_or_phone)
        return self

    def fill_password(self, password: str) -> "LoginModal":
        self.container.get_by_placeholder("************").fill(password)
        return self

    def submit(self) -> None:
        self.container.get_by_role("button", name="Login").click()

    def login(self, email_or_phone: str, password: str) -> None:
        self.fill_email(email_or_phone)
        self.fill_password(password)
        self.submit()

    def expect_invalid_credentials_toast(self) -> None:
        toast_region = self.page.get_by_role("region", name=re.compile(r"^Notifications", re.I))
        expect(toast_region.get_by_text("Invalid Credentials")).to_be_visible()

