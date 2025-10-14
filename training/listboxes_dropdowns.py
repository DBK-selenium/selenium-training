import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver = webdriver.Chrome(opts)

driver.get('https://www.irctc.com/nget/train-Search')
time.sleep(2)

driver.find_element('xpath','(//div[@role="button"])[1]').click()
time.sleep(2)

driver.find_element('xpath','//span[text()="AC 3 Tier(3A)"]').click()
time.sleep(2)

driver.find_element('xpath','(//div[@role="button"])[2]').click()
time.sleep(2)

driver.find_element('xpath','//span[text()="PREMIUM TATKAL"]').click()
time.sleep(2)
######################

