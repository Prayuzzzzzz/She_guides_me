import time

from playwright.sync_api import Page

from pages.create_post_page import CreatePostPage


def test_create_post_valid_submission(my_profile_page: Page) -> None:
    create = CreatePostPage(my_profile_page)
    create.open_modal_from_my_profile()
    unique = f"E2E post {time.time_ns()}"
    create.fill_content(unique).set_visibility("Universal")
    create.submit_accepting_business_confirm()
    create.expect_modal_closed()
    create.expect_post_visible_in_feed(unique)


def test_create_post_empty_shows_validation(my_profile_page: Page) -> None:
    create = CreatePostPage(my_profile_page)
    create.open_modal_from_my_profile()
    create.clear_content()
    create.submit_without_dialog_handler()
    create.expect_content_required_message()


def test_create_post_whitespace_only_shows_validation(my_profile_page: Page) -> None:
    create = CreatePostPage(my_profile_page)
    create.open_modal_from_my_profile()
    create.fill_content("   \n\t  ")
    create.submit_without_dialog_handler()
    create.expect_content_required_message()
