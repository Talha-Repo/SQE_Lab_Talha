from selenium import webdriver
import time

driver = webdriver. Chrome

driver.get("https://www.google.com/")
time.sleep(2)
titleBefore = driver.title

driver.refresh()
time.sleep(2)
titleAfter = driver.title

print("Title before : ",titleBefore)
print("Title After : ",titleAfter)

if titleBefore == titleAfter:
    print("Title Are Same")
else:
   print("Title are not the Same")

driver.quit()