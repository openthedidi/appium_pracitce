from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# ── INTELLI-EMS C (com.dexatek.ESG) 場域(下拉)點擊測試 ──
# 這個 app 的畫面是 WebView(Element Plus 寫的網頁),native 的 UiAutomator2
# 看不到裡面的元素,所以要切到 WEBVIEW context,用網頁 locator(CSS / XPath)。
#
# 前置需求:
#   appium server 要允許自動下載 chromedriver,啟動時加旗標:
#       appium --allow-insecure=uiautomator2:chromedriver_autodownload
#   (第一次切 webview 時會自動抓對應 Chrome 版本的 chromedriver)

desired_caps = {}
desired_caps['platformName'] = 'Android'
desired_caps['platformVersion'] = '16'
desired_caps['deviceName'] = 'Android'
desired_caps['automationName'] = 'UiAutomator2'
desired_caps['appPackage'] = 'com.dexatek.ESG'
desired_caps['appActivity'] = 'com.dexatek.esg.MainActivity'
desired_caps['noReset'] = True
# 切 webview 時自動下載對應 chromedriver(需搭配 server 的 --allow-insecure)
desired_caps['chromedriverAutodownload'] = True

capabities_options = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote(command_executor='http://127.0.0.1:4723', options=capabities_options)

wait = WebDriverWait(driver, 20)

# 要選的目標場域,以及這個下拉預期會有的所有選項
TARGET_FIELD = 'TestField'
EXPECTED_OPTIONS = ['HadHub', 'onlyEndDevice', 'emptyArea', TARGET_FIELD]

# 場域下拉鈕:Element Plus 的 button,有 app 自訂、穩定的 class 'toggle-home-trigger'
FIELD_TRIGGER = (By.CSS_SELECTOR, 'button.toggle-home-trigger')


def option_locator(name):
    # 下拉展開後的選單項目(限定在 el-dropdown-menu__item 裡,用文字定位)
    return (
        By.XPATH,
        f'//li[contains(@class, "el-dropdown-menu__item")][normalize-space()="{name}"]',
    )


try:
    # 1. 切換到 WebView context(畫面內容都在這裡)
    wait.until(lambda d: 'WEBVIEW_com.dexatek.ESG' in d.contexts)
    driver.switch_to.context('WEBVIEW_com.dexatek.ESG')
    print('已切換到 context:', driver.current_context)

    # 2. 點開場域下拉(用 aria-expanded 確保是「開」的狀態,避免殘留開合造成 flaky)
    trigger = wait.until(EC.element_to_be_clickable(FIELD_TRIGGER))
    print('點擊前的場域:', trigger.text)
    if trigger.get_attribute('aria-expanded') != 'true':
        trigger.click()
    wait.until(lambda d: trigger.get_attribute('aria-expanded') == 'true')
    time.sleep(0.5)

    # 3. 驗證下拉選單的選項都有出現
    for name in EXPECTED_OPTIONS:
        option = wait.until(EC.visibility_of_element_located(option_locator(name)))
        print('找到場域選項:', option.text)

    # 4. 選擇目標場域
    wait.until(EC.element_to_be_clickable(option_locator(TARGET_FIELD))).click()
    time.sleep(1.5)

    # 5. 斷言:下拉鈕文字已變成所選的場域
    selected_text = wait.until(EC.presence_of_element_located(FIELD_TRIGGER)).text
    print('選擇後的場域:', selected_text)
    assert selected_text == TARGET_FIELD, \
        f'場域沒有切換成功,預期 {TARGET_FIELD},實際 {selected_text}'

    print('✅ 場域點擊測試通過')

finally:
    time.sleep(2)
    driver.quit()
