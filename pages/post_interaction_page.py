from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class PostInteractionPage(BasePage):
    """Like and comment controls on ABC feed posts (home ``/`` after logo navigation)."""

    _COUNT_BUTTON = re.compile(r"^\d+$")

    def post_card(self, post_body_text: str) -> Locator:
        """Scope locators to a single feed card using the post body paragraph (exact match)."""
        body = self.page.get_by_text(post_body_text, exact=True)
        return body.locator("xpath=..")

    def like_button(self, post: Locator) -> Locator:
        """First numeric action is like (count in the accessible name)."""
        return post.get_by_role("button", name=self._COUNT_BUTTON).nth(0)

    def comment_toggle(self, post: Locator) -> Locator:
        """Second numeric action opens / focuses the comment thread."""
        return post.get_by_role("button", name=self._COUNT_BUTTON).nth(1)

    def open_comment_composer(self, post: Locator) -> None:
        self.comment_toggle(post).click()

    def comment_input(self, post: Locator) -> Locator:
        return post.get_by_placeholder("Write a comment...")

    def submit_comment_button(self, post: Locator) -> Locator:
        """The app labels the primary submit control **Unveil**."""
        return post.get_by_role("button", name="Unveil")

    def cancel_comment_button(self, post: Locator) -> Locator:
        return post.get_by_role("button", name="Cancel")

    def click_like(self, post: Locator) -> None:
        self.like_button(post).click()

    def fill_comment(self, post: Locator, text: str) -> "PostInteractionPage":
        self.comment_input(post).fill(text)
        return self

    def submit_comment(self, post: Locator) -> None:
        self.submit_comment_button(post).click()

    def expect_like_count(self, post: Locator, count: int) -> None:
        expect(self.like_button(post)).to_have_accessible_name(str(count))

    def expect_comment_visible(self, post: Locator, text: str) -> None:
        expect(post.get_by_text(text, exact=True)).to_be_visible()

    def expect_unveil_hidden_when_comment_empty(self, post: Locator) -> None:
        expect(self.submit_comment_button(post)).to_have_count(0)
