from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

def test_sort_low_to_high(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    dropdown.select_by_value("lohi")

    prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    price_list = [float(p.text.replace("$", "")) for p in prices]

    assert price_list == sorted(price_list)

def test_sort_high_to_low(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    dropdown.select_by_value("hilo")

    prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    price_list = [float(p.text.replace("$", "")) for p in prices]

    assert price_list == sorted(price_list, reverse=True)
