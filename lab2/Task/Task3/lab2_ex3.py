from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.w3schools.com/html/html_forms.asp')

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
print('Total text inputs:', len(inputs))

for num in inputs:
    print('Input name:', num.get_attribute('name'))

driver.quit()