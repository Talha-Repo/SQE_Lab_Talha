from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

male = driver.find_element(By.XPATH, "//input[@id-'gender-radio-1']")
female = driver.find_element(By.XPATH, "//input[@id='gender-radio-2']")

driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()
print("Male :",male.is_selected())

driver.find_element(By.XPATH, "//label[@for='gender-radio-2']").click()
print("Female :", female.is_selected())
print("Male :", male.is_selected())

time.sleep(5)
driver.quit()