from playwright.sync_api import expect

# Scenario 1: Valid Login
def test_valid_login(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

# Scenario 2: Login with Locked Out User
def test_locked_out_user(page):
    page.goto("https://www.saucedemo.com")

    page.locator("#user-name").fill("locked_out_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    error = page.locator("[data-test='error']")

    expect(error).to_be_visible()

# Scenario 3: Login with Invalid Password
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
# Scenario 4: Verify Inventory Page
def test_inventory_page(logged_in_page):
    expect(logged_in_page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(
        logged_in_page.locator(".title")
    ).to_have_text("Products")

# Scenario 5: Add Product to Cart
def test_add_product_to_cart(logged_in_page):
    page = logged_in_page

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    cart_badge = page.locator("[data-test='shopping-cart-badge']")

    expect(cart_badge).to_be_visible()
    expect(cart_badge).to_have_text("1")

    page.locator("[data-test='shopping-cart-link']").click()

    # expect(
    #     page.locator("[data-test='inventory-item-name']")
    # ).to_have_text("Sauce Labs Backpack")

    expect(
    page.get_by_text("Sauce Labs Backpack", exact=True)
).to_be_visible()


# Scenario 6: Remove Product from Cart
def test_remove_product_from_cart(logged_in_page):
    page = logged_in_page
    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()
    page.locator(
        "[data-test='remove-sauce-labs-backpack']"
    ).click()
    expect(
        page.locator("[data-test='shopping-cart-badge']")
    ).not_to_be_visible()
    page.locator("[data-test='shopping-cart-link']").click()
    expect(
        page.locator("[data-test='inventory-item']")
    ).to_have_count(0)

# Scenario 7: Sort Products - Price Low to High
def test_sort_products_low_to_high(logged_in_page):
    page = logged_in_page
    page.locator("[data-test='product-sort-container']").select_option(
        "lohi"
    )
    prices = page.locator(".inventory_item_price").all_text_contents()
    price_list = [float(price.replace("$", "")) for price in prices]
    assert price_list == sorted(price_list)

# Scenario 8: Logout
def test_logout(logged_in_page):
    page = logged_in_page   
    page.locator("#react-burger-menu-btn").click()  
    logout_link = page.locator("#logout_sidebar_link")
    expect(logout_link).to_be_visible()  
    logout_link.click()    
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator("#login-button")).to_be_visible()