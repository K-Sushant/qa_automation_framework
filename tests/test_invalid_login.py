from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.load()
    login.login("wrong_user", "wrong_pass")

    error = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert error.is_displayed()
