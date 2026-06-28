"""依平台建立 driver 與對應的 Page Object。

把「怎麼建 driver」「選哪個 Page」集中在這裡,
測試與 fixture 就不需要知道 Android / iOS 的差別。
"""

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

import config
from field_selector_page import PAGE_BY_PLATFORM

_OPTIONS_BY_PLATFORM = {
    "android": UiAutomator2Options,
    "ios": XCUITestOptions,
}


def create_driver(platform):
    platform = platform.lower()
    if platform not in config.CAPS_BY_PLATFORM:
        raise ValueError(f"未知平台: {platform}(只支援 android / ios)")

    options = _OPTIONS_BY_PLATFORM[platform]().load_capabilities(
        config.CAPS_BY_PLATFORM[platform]
    )
    driver = webdriver.Remote(config.APPIUM_SERVER, options=options)
    # 每個測試從乾淨的首頁開始:先關掉 app 程序再重開。
    # 這只是結束程序、不清除資料,所以登入狀態還在,但會清掉上次殘留的 UI
    # 狀態(例如上次沒關的彈窗),確保測試之間互不影響。
    driver.terminate_app(config.APP_ID)
    driver.activate_app(config.APP_ID)
    return driver


def create_field_page(driver, platform):
    return PAGE_BY_PLATFORM[platform.lower()](driver)
