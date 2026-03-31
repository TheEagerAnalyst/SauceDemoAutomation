import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class ProductSelection:
    def __init__(self, driver):
        self.driver = driver
        self.product_sort = (By.CSS_SELECTOR, "select[class*='product_sort_container']")
        self.product_add = (By.ID, "add-to-cart-sauce-labs-onesie")
        self.checkout_click = (By.CSS_SELECTOR, "a[class = 'shopping_cart_link']")



    def select_sort(self):
# filter price low to high
        sort = Select(self.driver.find_element(*self.product_sort))
        sort.select_by_value("lohi")
        time.sleep(5)

# The add product page
    def product_addp(self):
        self.driver.find_element(*self.product_add).click()

    def checkout_last_click(self):
        self.driver.find_element(*self.checkout_click).click()
        print("Sucessfully added to cart")