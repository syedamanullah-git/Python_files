import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.drivers.edge import EdgeChromiumDriver


class SeleniumFirst():

    def launch(self):
        browser = webdriver.Chrome()
        browser.maximize_window()
        #self.browser.get("https://www.facebook.com")
        browser.get("https://artoftesting.com/samplesiteforselenium")
        Text =browser.find_element(by=By.ID, value='fname')
        #Text = browser.find_element (by =By.CSS_SELECTOR,value="aria-label="Email address or phone number"")
        Text.send_keys("SYED")
        Text.clear()
        Text.send_keys("Aman")

        time.sleep(20)




obj = SeleniumFirst()
obj.launch()
