from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

first_alert = driver.switch_to.alert
print(first_alert.text)
first_alert.accept()

first_result = driver.find_element(By.ID, "confirmResult")
print("After Accept:", first_result.text)

driver.find_element(By.ID, "confirmButton").click()

second_alert = driver.switch_to.alert
print(second_alert.text)
second_alert.dismiss()

second_result = driver.find_element(By.ID, "confirmResult")
print("After Dismiss:", second_result.text)

time.sleep(2)
driver.quit()