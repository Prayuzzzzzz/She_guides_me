
from pages.home_page import HomePage
from pages.profile_page import ProfilePage


def test_login_valid_credentials_redirects_to_profile(page):
    home = HomePage(page).open()
    login = home.open_login()

    login.login("testshe@yopmail.com", "Password@123")

    ProfilePage(page).expect_on_profile()


def test_login_invalid_credentials_shows_error_toast(page):
    home = HomePage(page).open()
    login = home.open_login()

    login.login("invalidemail@gmail.com", "wrongpass@123")
    login.expect_invalid_credentials_toast()
    page.screenshot(path="error.jpg")

