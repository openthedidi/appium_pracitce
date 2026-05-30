from appium import webdriver
from appium.options.android import UiAutomator2Options
import time



desired_caps = {}
desired_caps['platformName'] = 'Android'
desired_caps['platformVersion'] = '16'
desired_caps['deviceName'] = 'Android'
desired_caps['automationName'] = 'UiAutomator2'
desired_caps['appActivity'] = 'com.swaglabsmobileapp.MainActivity'
desired_caps['app'] = '/Users/chunyen/Downloads/Android/Android.SauceLabs.Mobile.Sample.app.2.7.1.apk'


capabities_options = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote(command_executor='http://127.0.0.1:4723', options=capabities_options)


time.sleep(5)
driver.quit()