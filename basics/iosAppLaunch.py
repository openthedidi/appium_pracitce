from appium import webdriver
from appium.options.ios import XCUITestOptions
import time



desired_caps = {}
desired_caps['platformName'] = 'ios'
desired_caps['platformVersion'] = '18.7.9'
desired_caps['deviceName'] = 'iPhone'
desired_caps['automationName'] = 'XCUITest'
desired_caps['app'] = ''
desired_caps['udid'] = ''
desired_caps['xcodeOrgId'] = ''
desired_caps['xcodeSigningId'] = ''


capabities_options = XCUITestOptions().load_capabilities(desired_caps)
driver = webdriver.Remote(command_executor='http://127.0.0.1:4723', options=capabities_options)


time.sleep(5)
driver.quit()