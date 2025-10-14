import time
from selenium import Webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver=webdriver.Chrome(opts)

driver.get('https://www.makemytrip.com/')
driver.maximize_window()
time.sleep(2)

#####closeing the login form
driver.find_element('xpath','//span[@class="commonModal__close"]').click()
time.sleep(2)

##click on departure
driver.find_element('xpath','//span[text()="Departure"]').click()
time.sleep(2)

while True:
    month=driver.find_element('xpath','(//div[@class="DayPicker-Caption"])[1]')
    print(month.text)

    if month.text =='February 2026':
        driver.find_element('xpath','(//p[text()="20"])[1]').click()
        break
    else:
        driver.find_element('xpath','//span[@aria-label="Next Month"]').click()
