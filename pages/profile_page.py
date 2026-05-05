from __future__ import annotations

import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class ProfilePage(BasePage):
    def expect_on_profile(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/profile(?:/)?$", re.I))

