from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "promtButton").click()

prompt = driver.switch_to.alert
print(prompt.text)

prompt.send_keys("Talha")
prompt.accept()

response = driver.find_element(By.ID, "promptResult")
print(response.text)

if "Talha" in response.text:
    print("Name is verified")

time.sleep(2)
driver.quit()