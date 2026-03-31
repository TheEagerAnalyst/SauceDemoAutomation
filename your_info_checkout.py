from selenium.webdriver.common.by import By
import time
import pytest


class YourInfoPage:
    def __init__(self,driver):
        self.driver = driver
        self.firstname = (By.ID, "first-name")
        self.lastname = (By.ID, "last-name")
        self.pincode =  (By.ID, "postal-code")
        self.conti = (By.ID, "continue")

    def yourinfo(self):
        self.driver.find_element(*self.firstname).send_keys("Kritika")
        self.driver.find_element(*self.lastname).send_keys("Katiyar")
        self.driver.find_element(*self.pincode).send_keys("226016")
        self.driver.find_element(*self.conti).click()

