from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class CreatePostPage(BasePage):
    """ABC (Advertise-Broadcasting Channel) composer on /profile/me — opens as a modal."""

    @property
    def container(self) -> Locator:
        return self.page.get_by_role("heading", name="Create New Post").locator("..")

    def open_modal_from_my_profile(self) -> "CreatePostPage":
        """Assume the browser is already on ``/profile/me``; opens the create-post modal."""
        self.page.get_by_placeholder(re.compile(r"Post on Advertise-Broadcasting", re.I)).click()
        return self.wait_for_modal_visible()

    def wait_for_modal_visible(self) -> "CreatePostPage":
        expect(self.page.get_by_role("heading", name="Create New Post")).to_be_visible()
        return self

    def content_input(self) -> Locator:
        return self.container.locator('textarea[name="content"]')

    def fill_content(self, text: str) -> "CreatePostPage":
        self.content_input().fill(text)
        return self

    def clear_content(self) -> "CreatePostPage":
        self.content_input().clear()
        return self

    def set_visibility(self, label: str) -> "CreatePostPage":
        """``label`` is the visible option text, e.g. ``Universal`` or ``Private``."""
        self.container.get_by_role("combobox").select_option(label=label)
        return self

    def submit_accepting_business_confirm(self) -> None:
        """Clicks Post and accepts the native confirm about business-only content."""
        self.page.once("dialog", lambda d: d.accept())
        self.container.get_by_role("button", name="Post").click()

    def submit_without_dialog_handler(self) -> None:
        """Use when no confirm is expected (e.g. validation-only path)."""
        self.container.get_by_role("button", name="Post").click()

    def close_modal(self) -> None:
        self.container.locator("button").first.click()

    def expect_modal_closed(self) -> None:
        expect(self.page.get_by_role("heading", name="Create New Post")).not_to_be_visible()

    def expect_content_required_message(self) -> None:
        expect(self.container.get_by_text("Content is required")).to_be_visible()

    def expect_post_visible_in_feed(self, text: str) -> None:
        expect(self.page.get_by_text(text, exact=True).first).to_be_visible()
