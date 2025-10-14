import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver=webdriver.Chrome(opts)

driver.get('https://www.tricentis.com/speed/')
time.sleep(2)

driver.find_element('partial link test','Books')
time.sleep(2)