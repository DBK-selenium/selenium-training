# def test_login():
#     print("login executing")
#
# def test_logout():
#     print("logout executing")
#
    ################
import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

class TestRegister:

    def test_reg_link (self):
        driver.find_element('xpath','//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self):
        driver.find_element('id','gender-male').click()

    def test_firstname(self):
        driver.find_element('id','FirstName').send_keys('Akhil')

    def test_lastname(self):
        driver.find_element('id','LastName').send_keys('John')

    def test_reg_email(self):
        driver.find_element('id','Email').send_keys('Akhil@gmail.com')

    def test_reg_pwd(self):
        driver.find_element('id','Password').send_keys('AKhil@12345')

    def test_confirm_pwd(self):
        driver.find_element('id','ConfirmPassword').send_keys('AKhil@12345')
        time.sleep(2)

class TestLogin:
    def test_login_link(self):
        driver.find_element('xpath','//a[text()="Log in"]').click()

    def test_login_email(self):
        driver.find_element('id','Email').send_keys('Akhil@gmail.com')

    def test_login_pwd(self):
        driver.find_element('id','Password').send_keys('AKhil@12345')