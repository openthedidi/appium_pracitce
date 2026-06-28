"""場域選擇器測試 —— 同一份測試,Android / iOS 共用。

注意:整支測試「沒有任何平台判斷(if android / if ios)」。
平台差異全部被關在 field_page(Page Object)的 locator 裡。
換平台只要改 PLATFORM 環境變數或 --platform 參數,測試碼一個字都不用動。
"""

import pytest
from selenium.webdriver.support.ui import WebDriverWait

from config import APP_ID

# 同一個帳號,兩個平台看到的場域資料相同
EXPECTED_FIELDS = ["桃園工廠", "板橋家"]


# ── 跨平台:沒標 marker,Android / iOS 都會跑 ──
def test_open_field_selector_shows_options(field_page):
    """點開頂部 logo 的場域選擇器,應列出所有預期的場域"""
    field_page.open()
    field_page.assert_options(EXPECTED_FIELDS)


# ── 平台專屬:用 marker 區分,不符合的平台會自動 skip ──
@pytest.mark.android
def test_android_current_package(driver):
    """current_package 是 Android(UiAutomator2)專屬 API,iOS 會直接報錯,
    所以這支標 @pytest.mark.android,只在 Android 執行。"""
    # app 剛被 terminate+activate,等它回到前景再驗(避免時序問題)
    WebDriverWait(driver, 10).until(lambda d: d.current_package == APP_ID)


@pytest.mark.ios
def test_ios_platform_name(driver):
    """示範 iOS 專屬測試:只在 iOS 執行。"""
    assert driver.capabilities["platformName"].lower() == "ios"
