from __future__ import annotations

import re
from dataclasses import dataclass

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


@dataclass(frozen=True)
class ChatInputElements:
    message_input: Locator
    send_button: Locator
    upload_image_button: Locator
    attach_file_button: Locator


class ChatPage(BasePage):
    URL_RE = re.compile(r".*/profile/chats/\d+(?:/)?$", re.I)

    def expect_on_thread(self) -> "ChatPage":
        expect(self.page).to_have_url(self.URL_RE)
        expect(self.message_input).to_be_visible()
        return self

    @property
    def message_input(self) -> Locator:
        return self.page.get_by_role("textbox", name="Type a message...")

    @property
    def send_button(self) -> Locator:
        return self.page.get_by_role("button", name="Send")

    @property
    def upload_image_button(self) -> Locator:
        return self.page.get_by_role("button", name="Upload Image")

    @property
    def attach_file_button(self) -> Locator:
        return self.page.get_by_role("button", name="Attach File")

    def input_elements(self) -> ChatInputElements:
        """
        Canonical chat composer controls discovered on the page:
        - message textbox (label: "Type a message...")
        - Send button (disabled when textbox empty)
        - Upload Image button
        - Attach File button
        """
        return ChatInputElements(
            message_input=self.message_input,
            send_button=self.send_button,
            upload_image_button=self.upload_image_button,
            attach_file_button=self.attach_file_button,
        )

    def fill_message(self, message: str) -> "ChatPage":
        self.message_input.fill(message)
        return self

    def clear_message(self) -> "ChatPage":
        self.message_input.fill("")
        return self

    def send_message(self, message: str) -> "ChatPage":
        self.fill_message(message)
        expect(self.send_button).to_be_enabled()
        self.send_button.click()
        return self

    def expect_send_disabled(self) -> "ChatPage":
        expect(self.send_button).to_be_disabled()
        return self

    def expect_message_visible(self, message: str) -> "ChatPage":
        # Scope to main chat thread area to avoid matching sidebar text.
        main = self.page.get_by_role("main")
        expect(main.get_by_text(message, exact=True).last).to_be_visible()
        return self

