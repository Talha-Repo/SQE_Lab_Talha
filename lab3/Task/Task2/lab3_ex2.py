from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

checkbox = driver.find_element(By.XPATH, "//input[@id='hobbies-checkbox-1']")

print("Initial State:", checkbox.is_selected())

driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-1']").click()
print("After First Click:", checkbox.is_selected())

driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-1']").click()
print("After Second Click:", checkbox.is_selected())

time.sleep(5)
driver.quit()