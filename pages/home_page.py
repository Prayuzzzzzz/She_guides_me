from __future__ import annotations

import re
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.login_modal import LoginModal


class HomePage(BasePage):
    def open(self) -> "HomePage":
        self.page.goto("/")
        expect(self.page).to_have_url(re.compile(r".*sheguidesme\.com.*"))
        return self

    def open_login(self) -> LoginModal:
        self.page.get_by_role("navigation").get_by_role("button", name="Login").click()
        return LoginModal(self.page).wait_for_visible()