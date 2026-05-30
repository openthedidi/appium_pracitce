# Appium Practice (Python)

使用 Python + Appium 進行行動應用自動化測試的練習專案。

---

## 環境需求與安裝

### 共同需求

- Python 3.9+
- Node.js 18+（Appium 需要）
- Appium Server 2.x

安裝 Appium Server：

```bash
npm install -g appium
```

安裝 Python 套件：

```bash
pip install Appium-Python-Client pytest pytest-html
```

---

### macOS

#### 1. 安裝 Homebrew（若尚未安裝）

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### 2. 安裝 Node.js

```bash
brew install node
```

#### 3. 安裝 Xcode（iOS 測試）

從 App Store 安裝 Xcode，並安裝 Command Line Tools：

```bash
xcode-select --install
```

#### 4. 安裝 XCUITest Driver（iOS）

```bash
appium driver install xcuitest
```

#### 5. 安裝 UIAutomator2 Driver（Android）

```bash
appium driver install uiautomator2
```

#### 6. 安裝 Android Studio（Android 測試）

從 [https://developer.android.com/studio](https://developer.android.com/studio) 下載安裝，並設定環境變數：

```bash
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

---

### Windows

#### 1. 安裝 Node.js

從 [https://nodejs.org](https://nodejs.org) 下載 LTS 版本安裝。

#### 2. 安裝 Python

從 [https://www.python.org](https://www.python.org) 下載安裝，**安裝時勾選「Add Python to PATH」**。

#### 3. 安裝 Appium

```powershell
npm install -g appium
```

#### 4. 安裝 UIAutomator2 Driver（Android）

```powershell
appium driver install uiautomator2
```

#### 5. 安裝 Android Studio（Android 測試）

從 [https://developer.android.com/studio](https://developer.android.com/studio) 下載安裝，並在系統環境變數中新增：

```
ANDROID_HOME = C:\Users\<你的使用者名稱>\AppData\Local\Android\Sdk
```

並將以下路徑加入 `PATH`：

```
%ANDROID_HOME%\emulator
%ANDROID_HOME%\platform-tools
```

#### 6. 安裝 Windows Application Driver（Windows App 測試，選用）

從 [WinAppDriver GitHub](https://github.com/microsoft/WinAppDriver/releases) 下載安裝，並啟用「開發人員模式」。

---

## 驗證安裝

```bash
appium --version
python --version
appium driver list --installed
```

---

## 執行測試

```bash
pytest tests/ -v --html=reports/report.html
```
