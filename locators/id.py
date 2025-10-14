import time
from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver=webdriver.Chrome(opts)
#launch the application
driver.get('https://www.saucedemo.com/')
time.sleep(2)

driver.find_element('id','username').send_keys('standard user')
time.sleep(1)
driver.find_element('id','password').send_keys('secret sauce')
time.sleep(1)
driver.find_element('id','login-button').click()
time.sleep(3)
driver.find_element('id','react-burger-menu-btn').click()
time.sleep(2)
driver.find_element('id','logout_sidebar_link').click()


###