import pytest

@pytest.fixture
def logged_in_page(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    page.wait_for_url("**/inventory.html")

    return page


    