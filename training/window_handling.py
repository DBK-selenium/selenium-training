# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Google+"]').click()
# time.sleep(2)
#
# handles = driver.window_handles
# print(handles)
#
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# driver.find_element('xpath','//input[@placeholder= "Search blog"]').send_keys('Google pixel 10')
#
# ####switch back to the parent window
# driver.switch_to.window(handles[0])
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="YouTube"]').click()
# time.sleep(2)
#
# handles2 = driver.window_handles
# print(handles2)      ## [parent, child1,child2]
#
# ##switch the driver to the child2
# driver.switch_to.window(handles2[2])
# time.sleep(2)
#
# driver.find_element('xpath','//input[@name="Search_query"]').send_keys('python selenium')
#
#
#
# #############################################
#
#
