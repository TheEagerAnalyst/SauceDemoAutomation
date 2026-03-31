import time

from selenium.webdriver.common.by import By


class Finish:
    def __init__(self, driver):
        self.driver = driver
        self.fins =(By.ID, "finish")



    def finishl(self):
        self.driver.find_element(*self.fins).click()
        print("Finished & Executed Successfully")
