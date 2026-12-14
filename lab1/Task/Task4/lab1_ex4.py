from selenium import webdriver
import time

driver = webdriver. Chrome()
driver.maximize_window

driver.get("https://www.canva.com/")
print("Title is :", driver.title)
print("Url : ", driver.current_url)
time.sleep(2)

driver.get("https://www.magnific.com/app")
print("\nTitle is :", driver.title)
print("Url : ", driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)

print("\nAfter back Title is :", driver.title)

driver.forward()
time.sleep(2)
print("\nAfter Forward Title is :", driver.title)

driver.refresh()
print("\n After Refreshing Title is :", driver.title)

driver.quit()