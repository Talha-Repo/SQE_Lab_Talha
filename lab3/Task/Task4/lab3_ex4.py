from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")

driver.switch_to.frame("iframeResult")

dropdown = Select(driver.find_element(By.XPATH, "//select[@id='cars']"))

dropdown.select_by_visible_text("Opel")
print("Selected by Text:", dropdown.first_selected_option.text)

dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

dropdown.select_by_value("audi")
print("Selected by Value:", dropdown.first_selected_option.text)

time.sleep(5)
driver.quit()
