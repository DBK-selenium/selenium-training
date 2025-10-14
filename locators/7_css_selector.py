
#####facebook####
import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

driver.find_element('css selector','input[name="firstname"]').send_keys('Barath')
time.sleep(2)
driver.find_element('css selector','input[aria-label="Surname"]').send_keys('kumar')
time.sleep(2)
driver.find_element('css selector','input[aria-label="Mobile number or email address"]').send_keys('barath@gmail.com')
time.sleep(1)
driver.find_element('css selector','input[type="password"]').send_keys('barath@123')
time.sleep(2)


####


