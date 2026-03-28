from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_logout(driver):
    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    driver.find_element(By.ID, "react-burger-menu-btn").click()
    driver.find_element(By.ID, "logout_sidebar_link").click()

    assert "saucedemo" in driver.current_url
