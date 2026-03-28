from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def login_and_go(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

def test_add_single_item(driver):
    login_and_go(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

def test_add_multiple_items(driver):
    login_and_go(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "2"

def test_remove_item(driver):
    login_and_go(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0
