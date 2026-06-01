from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time



desired_caps = {}
desired_caps['platformName'] = 'Android'
desired_caps['platformVersion'] = '16'
desired_caps['deviceName'] = 'Android'
desired_caps['automationName'] = 'UiAutomator2'
desired_caps['appPackage'] = 'com.wdiodemoapp'
desired_caps['appActivity'] = 'com.wdiodemoapp.MainActivity'
desired_caps['app'] = '/Users/chunyen/Downloads/Android/Android-NativeDemoApp-0.4.0.apk'


capabities_options = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote(command_executor='http://127.0.0.1:4723', options=capabities_options)

wait = WebDriverWait(driver, 20)

wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.TextView[@text="Login"]'))).click()
time.sleep(3)

email_input = wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.EditText[@content-desc="input-email"]')))
password_input = wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.EditText[@content-desc="input-password"]')))
login_button = wait.until(EC.presence_of_element_located((By.XPATH, '//android.view.ViewGroup[@content-desc="button-LOGIN"]/android.view.ViewGroup')))

email_input.send_keys("234")
password_input.send_keys("234")
login_button.click()

time.sleep(5)


driver.quit()