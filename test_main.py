import time
import pytest
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from wikipedia import page

from Saucedemo import login_page
from Saucedemo.login_page import LoginPage
from Saucedemo.product_selection import ProductSelection
from Saucedemo.checkout_page import CheckoutPage
from Saucedemo.your_info_checkout import YourInfoPage
from Saucedemo.finish_page import Finish

def test_mainfile():
    driver = webdriver.Chrome()
    driver.implicitly_wait(3)
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()


    loginpage = LoginPage(driver)
    loginpage.login()


    #switch to alert
    wait = WebDriverWait(driver, 5)

    try:
        alert = wait.until(EC.alert_is_present())
        alert.accept()
    except:
        print("No alert present")
    driver.switch_to.default_content()

    productselection = ProductSelection(driver)
    productselection.select_sort()
    productselection.product_addp()
    productselection.checkout_last_click()


    checkoutpagelink= CheckoutPage(driver)
    checkoutpagelink.checkoutpage()

    yourinfopages = YourInfoPage(driver)
    time.sleep(10)
    yourinfopages.yourinfo()


    finished = Finish(driver)
    finished.finishl()
    # the login page
    # driver.find_element(By.ID,"user-name").send_keys("standard_user")
    # driver.find_element(By.ID,"password").send_keys("secret_sauce")
    # driver.find_element(By.ID,"login-button").click()

    # #filter price low to high
    # sort = Select(driver.find_element(By.CSS_SELECTOR,"select[class*='product_sort_container']"))
    # sort.select_by_value("lohi")
    # time.sleep(5)
    #
    # #The add product page
    # driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()
    #
    # #chekout button
    # driver.find_element(By.CSS_SELECTOR,"a[class = 'shopping_cart_link']").click()
    # print ("Sucessfully added to cart")

    # checkoutpage
    # driver.find_element(By.ID,"checkout").click()
    # time.sleep(5)



    # #yourinfo page
    # driver.find_element(By.ID,"first-name").send_keys("Kritika")
    # driver.find_element(By.ID,"last-name").send_keys("Katiyar")
    # driver.find_element(By.ID,"postal-code").send_keys("226016")
    # driver.find_element(By.ID, "continue").click()
    #
    # #finish page
    # driver.find_element(By.ID, "finish").click()
    # note = driver.find_element(By.XPATH, "//h2[text()='Thank you for your order!']")
    # assert note
    # print(note.text)
