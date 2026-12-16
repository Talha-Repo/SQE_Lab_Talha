from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.saucedemo.com/')

username = driver.find_element(By.ID, 'user-name')
print('Found by ID')

userName = driver.find_element(By.NAME, 'user-name')
print('Found by Name')

pwd = driver.find_element(By.CSS_SELECTOR, '#password')
print('Found by CSS Selector')

driver.quit()