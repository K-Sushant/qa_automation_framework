from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def setup_cart(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

def test_checkout_success(driver):
    setup_cart(driver)
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "first-name").send_keys("Test")
    driver.find_element(By.ID, "last-name").send_keys("User")
    driver.find_element(By.ID, "postal-code").send_keys("400001")
    driver.find_element(By.ID, "continue").click()
    driver.find_element(By.ID, "finish").click()

    assert "thank you" in driver.page_source.lower()

def test_checkout_missing_name(driver):
    setup_cart(driver)
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "continue").click()

    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    assert error.is_displayed()
