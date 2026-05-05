import time
import pytest
from pages.chat_page import ChatPage

@pytest.mark.chat
def test_send_valid_message(chat_thread_page):
    page = chat_thread_page
    chat = ChatPage(page).expect_on_thread()

    message = f"Automation message {int(time.time() * 1000)}"
    chat.send_message(message).expect_message_visible(message)


@pytest.mark.chat
def test_send_empty_message_disabled(chat_thread_page):
    page = chat_thread_page
    chat = ChatPage(page).expect_on_thread()

    chat.clear_message()
    chat.expect_send_disabled()


@pytest.mark.chat
def test_message_appears_after_sending(chat_thread_page):
    page = chat_thread_page
    chat = ChatPage(page).expect_on_thread()

    message = f"Verify appears {int(time.time() * 1000)}"
    chat.send_message(message)
    page.screenshot(path="chat_message.png")
    chat.expect_message_visible(message)

