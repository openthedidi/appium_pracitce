"""場域選擇器 Page Object —— 跨平台 POM 的核心示範。

設計重點:
  * 「測試流程」只寫一次,放在 FieldSelectorPage(父類別)。
  * 「每個平台的 locator」放在各自的子類別(Android / iOS)。
  * 測試程式只呼叫 open() / assert_options(),完全不碰平台細節。

這樣同一份測試就能跑在 Android 和 iOS 上,差異被「關」在 locator 裡。
"""

from appium.webdriver.common.appiumby import AppiumBy
from base_page import BasePage


class FieldSelectorPage(BasePage):
    """共用流程(兩平台一致)。子類別只要提供下面的 locator 來源。"""

    TRIGGER = None        # 開啟場域選擇器的元素(頂部 logo)
    DIALOG_TITLE = None   # 彈出選單的標題「場域」,用來判斷選單已開啟

    def option(self, name):
        """某個場域選項的 locator —— 平台各自實作"""
        raise NotImplementedError

    # ---------- 共用流程 ----------
    def open(self):
        """點開場域選擇器,等選單標題出現(若已經開著就不重複點)"""
        if not self.exists(self.DIALOG_TITLE):
            self.click(self.TRIGGER)
        self.wait_visible(self.DIALOG_TITLE)
        return self

    def assert_options(self, names):
        """確認每個預期的場域選項都有顯示"""
        for name in names:
            self.wait_visible(self.option(name))


class AndroidFieldSelectorPage(FieldSelectorPage):
    """Android(HITACHI 雲端智慧控,native / UiAutomator2)"""

    _PKG = "com.hitachi.TaiSEIA.smarthome"
    TRIGGER = (AppiumBy.ID, f"{_PKG}:id/view_region")
    DIALOG_TITLE = (AppiumBy.XPATH, '//*[@text="場域"]')

    def option(self, name):
        # 場域選項與標題同樣是 tv_title,所以用 text 精準鎖定該選項
        return (
            AppiumBy.XPATH,
            f'//*[@resource-id="{self._PKG}:id/tv_title" and @text="{name}"]',
        )


class IOSFieldSelectorPage(FieldSelectorPage):
    """iOS(同一個 app,native / XCUITest)"""

    TRIGGER = (AppiumBy.ACCESSIBILITY_ID, "NavigationHitachi")
    DIALOG_TITLE = (AppiumBy.ACCESSIBILITY_ID, "場域")

    def option(self, name):
        # iOS 的選項是 StaticText,name 就是場域名稱
        return (AppiumBy.ACCESSIBILITY_ID, name)


# 平台 → Page 類別,給 factory 使用
PAGE_BY_PLATFORM = {
    "android": AndroidFieldSelectorPage,
    "ios": IOSFieldSelectorPage,
}
