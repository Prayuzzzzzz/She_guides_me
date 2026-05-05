import time

from playwright.sync_api import Page, expect

from pages.create_post_page import CreatePostPage
from pages.post_interaction_page import PostInteractionPage


def _create_post_on_feed(page: Page, body: str) -> None:
    cp = CreatePostPage(page)
    cp.open_modal_from_my_profile().fill_content(body)
    cp.submit_accepting_business_confirm()
    cp.expect_modal_closed()


def test_like_post(post_feed_page: Page) -> None:
    interactions = PostInteractionPage(post_feed_page)
    body = f"E2E like {time.time_ns()}"
    _create_post_on_feed(post_feed_page, body)

    post = interactions.post_card(body)
    interactions.click_like(post)
    interactions.expect_like_count(post, 1)


def test_unlike_post(post_feed_page: Page) -> None:
    interactions = PostInteractionPage(post_feed_page)
    body = f"E2E unlike {time.time_ns()}"
    _create_post_on_feed(post_feed_page, body)

    post = interactions.post_card(body)
    interactions.click_like(post)
    interactions.expect_like_count(post, 1)
    interactions.click_like(post)
    interactions.expect_like_count(post, 0)


def test_add_valid_comment(post_feed_page: Page) -> None:
    interactions = PostInteractionPage(post_feed_page)
    body = f"E2E comment {time.time_ns()}"
    _create_post_on_feed(post_feed_page, body)

    post = interactions.post_card(body)
    interactions.open_comment_composer(post)
    comment_text = f"Automated comment {time.time_ns()}"
    interactions.fill_comment(post, comment_text).submit_comment(post)
    interactions.expect_comment_visible(post, comment_text)


def test_empty_comment_does_not_offer_submit(post_feed_page: Page) -> None:
    interactions = PostInteractionPage(post_feed_page)
    body = f"E2E empty comment {time.time_ns()}"
    _create_post_on_feed(post_feed_page, body)

    post = interactions.post_card(body)
    interactions.open_comment_composer(post)
    expect(interactions.comment_input(post)).to_be_empty()
    interactions.expect_unveil_hidden_when_comment_empty(post)
