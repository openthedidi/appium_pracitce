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

wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.TextView[@text="Forms"]'))).click()
time.sleep(3)

switch_btn = wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.Switch[@content-desc="switch"]')))
selection_btn = wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.EditText[@text="Select an item..."]')))
active_btn = wait.until(EC.presence_of_element_located((By.XPATH, '//android.view.ViewGroup[@content-desc="button-Active"]/android.view.ViewGroup')))



switch_btn.click()
selection_btn.click()

time.sleep(2)
#選第三個選項
# option=wait.until(EC.presence_of_element_located((By.XPATH, '//android.widget.CheckedTextView[@resource-id="android:id/text1" and @text="Appium is awesome"]')))
# print(option.get_attribute('text'))

options = wait.until(EC.presence_of_all_elements_located((By.XPATH,'')))
for option in options:
    print(option.get_attribute('text'))

option.click()

time.sleep(2)
active_btn.click()


time.sleep(5)


driver.quit()