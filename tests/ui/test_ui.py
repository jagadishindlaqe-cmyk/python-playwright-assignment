from playwright.sync_api import expect


def test_valid_login(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_locked_out_user(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("locked_out_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    error = page.locator("[data-test='error']")

    expect(error).to_be_visible()


def test_invalid_password(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()

    error = page.locator("[data-test='error']")

    expect(error).to_be_visible()

    expect(error).to_contain_text(
        "Username and password do not match"
    )

def test_inventory_page(logged_in_page):
    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(
        logged_in_page.locator(".title")
    ).to_have_text("Products")


def test_add_product_to_cart(logged_in_page):
    page = logged_in_page

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    cart_badge = page.locator("[data-test='shopping-cart-badge']")

    expect(cart_badge).to_be_visible()
    expect(cart_badge).to_have_text("1")

    page.locator("[data-test='shopping-cart-link']").click()

    expect(
        page.locator("[data-test='inventory-item-name']")
    ).to_have_text("Sauce Labs Backpack")



def test_remove_product_from_cart(logged_in_page):
    page = logged_in_page

    # Add the product to the cart
    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    # Remove the product
    page.locator(
        "[data-test='remove-sauce-labs-backpack']"
    ).click()

    # Verify the cart badge is no longer visible
    expect(
        page.locator("[data-test='shopping-cart-badge']")
    ).not_to_be_visible()

    # Open the cart
    page.locator("[data-test='shopping-cart-link']").click()

    # Verify the cart is empty
    expect(
        page.locator("[data-test='inventory-item']")
    ).to_have_count(0)


def test_sort_products_low_to_high(logged_in_page):
    page = logged_in_page

    # Select "Price (low to high)" from the dropdown
    page.locator("[data-test='product-sort-container']").select_option(
        "lohi"
    )

    # Get all product prices
    prices = page.locator(".inventory_item_price").all_text_contents()

    # Convert prices like "$7.99" to float values
    price_list = [float(price.replace("$", "")) for price in prices]

    # Verify the prices are sorted in ascending order
    assert price_list == sorted(price_list)


def test_logout(logged_in_page):
    page = logged_in_page

    # Open the side menu
    page.locator("#react-burger-menu-btn").click()

    # Verify the logout link is visible
    logout_link = page.locator("#logout_sidebar_link")
    expect(logout_link).to_be_visible()

    # Click Logout
    logout_link.click()

    # Verify user is redirected to the login page
    expect(page).to_have_url("https://www.saucedemo.com/")

    # Verify the login button is visible
    expect(page.locator("#login-button")).to_be_visible()