"""集中管理連線資訊與各平台 capabilities。

實務上這些值常改放到環境變數 / yaml,讓不同機器、不同裝置共用同一份程式碼。
這裡為了清楚,直接寫成 Python dict,並用註解標出哪些要換成你自己的值。
"""

# Appium server(Android、iOS 共用同一台)
APPIUM_SERVER = "http://127.0.0.1:4723"

# 兩個平台是「同一個 app」,bundleId / package 剛好一樣
APP_ID = "com.hitachi.TaiSEIA.smarthome"

# ── Android(UiAutomator2)──
ANDROID_CAPS = {
    "platformName": "Android",
    "appium:automationName": "UiAutomator2",
    "appium:appPackage": APP_ID,
    "appium:appActivity": "com.hitachi.TaiSEIA.iotcore.MainActivity",
    "appium:noReset": True,
    "appium:newCommandTimeout": 180,
}

# ── iOS(XCUITest,真機)──
# udid / xcodeOrgId / updatedWDABundleId 要換成你自己的(見 README)
IOS_CAPS = {
    "platformName": "iOS",
    "appium:automationName": "XCUITest",
    "appium:udid": "00008110-001A5C643698401E",
    "appium:deviceName": "Tony",
    "appium:platformVersion": "26.5",
    "appium:xcodeOrgId": "BBU5SYY5Y3",
    "appium:xcodeSigningId": "Apple Development",
    "appium:updatedWDABundleId": "com.chunyen.WebDriverAgentRunner",
    "appium:bundleId": APP_ID,
    "appium:noReset": True,
    "appium:wdaLaunchTimeout": 180000,
    "appium:newCommandTimeout": 180,
}

CAPS_BY_PLATFORM = {
    "android": ANDROID_CAPS,
    "ios": IOS_CAPS,
}
