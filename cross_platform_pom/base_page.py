"""所有 Page Object 的共同基底。

把「等待 + 找元素 + 點擊」這些跟平台無關的底層操作集中在這裡,
上層的 Page 只需要描述「要做什麼」,不必重複寫 WebDriverWait。
locator 一律用 (by, value) tuple,Android / iOS 都通用。
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        # 顯式等待:每 0.5 秒輪詢一次條件,成立就立刻往下,最多等 timeout 秒
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        """等元素出現在 DOM/階層中並回傳"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """等元素可點再點"""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def wait_visible(self, locator):
        """等元素顯示出來"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_gone(self, locator):
        """等元素消失(例如彈窗關閉)"""
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def exists(self, locator):
        """目前畫面上是否存在此元素(不等待)"""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
