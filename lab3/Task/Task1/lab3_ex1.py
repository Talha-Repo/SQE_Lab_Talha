from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

driver.find_element(By.XPATH, "//input[@id='firstName']").send_keys("Muhammad")
driver.find_element(By.XPATH, "//input[@id='lastName']").send_keys("Talha")
driver.find_element(By.XPATH, "//input[@id='userEmail']").send_keys("talha321@gmail.com")
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()
driver.find_element(By.XPATH, "//input[@id='userNumber']").send_keys("03141714714")

print("Full Name:", driver.find_element(By.XPATH, "//input[@id='firstName']").get_attribute("value") + " " + driver.find_element(By.XPATH, "//input[@id='lastName']").get_attribute("value"))
print("Email:", driver.find_element(By.XPATH, "//input[@id='userEmail']").get_attribute("value"))
print("Phone Number:", driver.find_element(By.XPATH, "//input[@id='userNumber']").get_attribute("value"))

time.sleep(5)
driver.quit()