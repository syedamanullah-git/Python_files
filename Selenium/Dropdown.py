from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class dropdown():

    def newuser(self):
        browser = webdriver.Chrome()
        browser.maximize_window()
        browser.get("https://www.facebook.com")
        browser.implicitly_wait(10)
        WebDriverWait(browser,60).until(
            EC.element_to_be_clickable((By.XPATH, "//*[@data-testid ='open-registration-form-button']")))
        createaccount = browser.find_element(by=By.XPATH, value="//*[@data-testid ='open-registration-form-button']")
        createaccount.click()
        dayDropdown = Select(browser.find_element(by=By.ID, value="day"))
        dayDropdown.select_by_value("4")
        time.sleep(40)







obj = dropdown()
obj.newuser()