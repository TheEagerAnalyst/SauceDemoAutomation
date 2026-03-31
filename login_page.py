import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username = (By.ID,"user-name")
        self.password = (By.ID,"password")
        self.loginBtn = (By.ID,"login-button")
        self.products_title = (By.CLASS_NAME, "title")

    def login(self):
        self.driver.find_element(*self.username).send_keys("standard_user")
        self.driver.find_element(*self.password).send_keys("secret_sauce")
        self.driver.find_element(*self.loginBtn).click()



