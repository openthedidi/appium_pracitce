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

# WebDriverWait 是「顯式等待」,本質是 polling(輪詢):
#   .until(條件) 會每隔 poll_frequency(預設 0.5 秒)執行一次條件,
#   一成立就立刻回傳(不會等滿),都不成立則最多等到 timeout 秒後丟 TimeoutException。
#   比 time.sleep(固定秒數)更有效率,也比死等更穩定。
#   完整簽名:WebDriverWait(driver, timeout, poll_frequency=0.5,
#                          ignored_exceptions=(NoSuchElementException,))
wait = WebDriverWait(driver, 20)   # 最多等 20 秒,每 0.5 秒輪詢一次

# 儀表板網址(有「場域」下拉的那頁)。注意要直接指到 /dashboard,
# 因為導到根目錄 '/' 會被路由到 /entry,那頁沒有場域下拉。
# 不管 app 目前停在哪個子頁,切到 webview 後導航到這裡,確保元素一定在。
HOME_URL = 'https://elsa.d3n0fdn0kq5l3c.amplifyapp.com/dashboard'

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
    # 0. 明確把 app 拉到前景。
    #    noReset=True 時,UiAutomator2 建立 session 後不一定會主動 launch app
    #    (有時手機會停在原本的桌面/別的畫面),所以這裡用 activate_app 強制
    #    啟動 com.dexatek.ESG。加了這行,不管跑測試前手機停在哪個畫面都沒差。
    driver.activate_app(desired_caps['appPackage'])
    print('已啟動 app,目前 activity:', driver.current_activity)

    # 1. 切換到 WebView context(畫面內容都在這裡)
    #    context 名稱不要寫死或用猜的 —— 用 driver.contexts 動態抓。
    #    driver.contexts 會回傳目前所有可切的 context,例如:
    #        ['NATIVE_APP', 'WEBVIEW_com.dexatek.ESG']
    #    WebView 的名稱規則是 'WEBVIEW_<appPackage>',但有些 app 後面會再接
    #    pid(WEBVIEW_xxx_1234),所以用 startswith('WEBVIEW') 找第一個最保險,
    #    就算改 package 或名稱變了也不會壞。
    #    WebView 可能要等一下才會出現(網頁載入 + chromedriver 冷啟動有時 >20 秒),
    #    所以這裡用一個比較長(40 秒)的 wait 專門等它,避免偶發逾時。
    webview = WebDriverWait(driver, 40).until(
        lambda d: next((c for c in d.contexts if c.startswith('WEBVIEW')), None)
    )
    driver.switch_to.context(webview)
    print('已切換到 context:', driver.current_context)

    # 1.5 導航到首頁。
    #     這是 SPA(單頁式網頁),app 可能停在別的子頁,場域下拉只在首頁的
    #     toolbar 上。切到 webview 後直接 driver.get 回首頁,確保元素一定在。
    #     (同網域、WebView 會保留登入 cookie/localStorage,所以不會被登出)
    driver.get(HOME_URL)
    print('目前網址:', driver.current_url)

    # 2. 點開場域下拉(用 aria-expanded 確保是「開」的狀態,避免殘留開合造成 flaky)
    trigger = wait.until(EC.element_to_be_clickable(FIELD_TRIGGER))
    print('點擊前的場域:', trigger.text)
    if trigger.get_attribute('aria-expanded') != 'true':
        trigger.click()
    # 等下拉真的展開(aria-expanded 變 true);選單項目的出現由第 3 步的
    # visibility_of_element_located 輪詢處理,所以這裡不需要再 sleep。
    wait.until(lambda d: trigger.get_attribute('aria-expanded') == 'true')

    # 3. 驗證下拉選單的選項都有出現
    for name in EXPECTED_OPTIONS:
        option = wait.until(EC.visibility_of_element_located(option_locator(name)))
        print('找到場域選項:', option.text)

    # 4. 選擇目標場域
    wait.until(EC.element_to_be_clickable(option_locator(TARGET_FIELD))).click()

    # 5. 斷言:下拉鈕文字已變成所選的場域。
    #    用 explicit wait 等文字更新(取代 sleep):text_to_be_present_in_element
    #    會輪詢直到 TARGET_FIELD 出現在按鈕文字裡,選擇生效就立刻往下走。
    wait.until(EC.text_to_be_present_in_element(FIELD_TRIGGER, TARGET_FIELD))
    selected_text = driver.find_element(*FIELD_TRIGGER).text
    print('選擇後的場域:', selected_text)
    assert selected_text == TARGET_FIELD, \
        f'場域沒有切換成功,預期 {TARGET_FIELD},實際 {selected_text}'

    print('✅ 場域點擊測試通過')

finally:
    # 這個 sleep 不是在等條件,只是讓你肉眼看一下結果再關閉,可自行移除。
    time.sleep(2)
    driver.quit()
