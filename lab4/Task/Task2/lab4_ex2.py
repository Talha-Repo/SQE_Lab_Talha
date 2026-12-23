from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

button = driver.find_element(By.ID, "confirmButton")
button.click()

confirm = driver.switch_to.alert
print(confirm.text)
confirm.dismiss()

message = driver.find_element(By.ID, "confirmResult")
print(message.text)

time.sleep(2)
driver.quit()