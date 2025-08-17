import pytest
from pages.home_page import HomePage
from pages.contact_page import ContactPage
from pages.shop_page import ShopPage
from pages.cart_page import CartPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def test_case_1(driver):
    """
    TC 1: Verify error messages on the Contact page.
    """
    home_page = HomePage(driver)
    home_page.go_to_contact_page()

    contact_page = ContactPage(driver)
    contact_page.click_submit_button()

    assert "Forename is required" in contact_page.get_forename_error()
    assert "Email is required" in contact_page.get_email_error()
    assert "Message is required" in contact_page.get_message_error()
    assert contact_page.is_error_present()

    contact_page.populate_mandatory_fields("John", "john.doe@example.com", "Hello World")
    contact_page.click_submit_button()
    assert not contact_page.is_error_present()

@pytest.mark.parametrize("run_count", range(5))
def test_case_2(driver, run_count):
    """
    TC 2: Validate successful submission message on the Contact page.
    """
    home_page = HomePage(driver)
    home_page.go_to_contact_page()

    contact_page = ContactPage(driver)
    contact_page.populate_mandatory_fields("John", "john.doe@example.com", "Hello World")

    contact_page.click_submit_button()

    success_message = contact_page.get_success_message()
    assert "Thanks John" in success_message
    assert "we appreciate your feedback." in success_message
    print(f"Test run {run_count + 1} passed.")

def test_case_3(driver):
    """
    Test case 3: Verify subtotal, price, and total on the Cart page.
    """
    home_page = HomePage(driver)
    home_page.go_to_shop_page()

    shop_page = ShopPage(driver)
    shop_page.buy_product("Stuffed Frog", 2)
    shop_page.buy_product("Fluffy Bunny", 5)
    shop_page.buy_product("Valentine Bear", 3)

    shop_page.go_to_cart_page()

    cart_page = CartPage(driver)
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".cart-item"))
    )

    frog_price = cart_page.product_price("Stuffed Frog")
    frog_subtotal = cart_page.product_subtotal("Stuffed Frog")
    assert frog_subtotal == frog_price * 2
    assert frog_price == 10.99

    bunny_price = cart_page.product_price("Fluffy Bunny")
    bunny_subtotal = cart_page.product_subtotal("Fluffy Bunny")
    assert bunny_subtotal == bunny_price * 5
    assert bunny_price == 9.99

    bear_price = cart_page.product_price("Valentine Bear")
    bear_subtotal = cart_page.product_subtotal("Valentine Bear")
    assert bear_subtotal == bear_price * 3
    assert bear_price == 14.99


    expected_total = frog_subtotal + bunny_subtotal + bear_subtotal
    actual_total = cart_page.total_price()
    assert actual_total == expected_total