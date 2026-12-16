from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org/")

anchor = driver.find_elements(By.TAG_NAME, 'a')

print("The total anchor tags in the wikepedia website are : ",len(anchor))
driver.quit()