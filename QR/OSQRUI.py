
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import time

class OnesiteQR:

        def __init__(self):
            self.driver = webdriver.Chrome()
        
        def open_browser(self):
              self.driver.get('https://osqr.howtodoapp.org/')
              time.sleep(2)
              print('Open Browser Success!')
              time.sleep(2)

        def login(self):
              self.driver.find_element(By.XPATH, '/html/body/div/header/div/div/div/button').click()
              time.sleep(2)

              self.driver.find_element(By.NAME,'email').send_keys('maymyathmue.solinxtechnology@gmail.com')
              time.sleep(2)

              self.driver.find_element(By.NAME,'password').send_keys('P@ssw0rd')
              time.sleep(2)

              self.driver.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[2]/div/div/div[2]/form/div/div[3]/button').click()
              time.sleep(2)

              print('Login Success')
              time.sleep(2)

        
        
        def qr_detail(self):
              #self.driver.find_element(By.XPATH,'//*[@id="root"]/header/div/div/div/div[2]/img').click()
              #time.sleep(2)

              self.driver.find_element(By.XPATH,'//*[@id="root"]/header/div/div/div/div[1]/a').click()
              time.sleep(2)

              self.driver.find_element(By.XPATH,'//*[@id="root"]/div[1]/div/div/div/div[2]/div/div/div/nav/a[2]').click()
              time.sleep(2)

              self.driver.find_element(By.XPATH,'//*[@id="root"]/div[1]/div/div/div/div[2]/div[3]/div[1]/div[2]/div[2]/div[1]/div[3]/button/p').click()
              time.sleep(2)
              print('detail')

              

        def home(self):
              self.driver.find_element(By.XPATH,'//*[@id="root"]/div[1]/section/div/div/div[2]/div/div[2]/div[1]/div[3]/div[2]/input').send_keys('youtube.com')
              time.sleep(2)
              
              self.driver.find_element(By.XPATH,'//*[@id="root"]/div[1]/section/div/div/div[2]/div/div[2]/div[1]/button').click()
              time.sleep(2)

              print("Generate QR success")

              self.driver.close()
        
            
        def main(self):
              self.open_browser()
              self.login()
              #self.qr_detail()
              self.home()

              time.sleep(2)

OnesiteQR().main()
