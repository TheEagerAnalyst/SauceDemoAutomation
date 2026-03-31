import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

class CheckoutPage:
    def __init__(self,driver):
        self.driver = driver
        self.checkoutButton = (By.ID,"checkout")


    def checkoutpage(self):
        self.driver.find_element(*self.checkoutButton).click()
