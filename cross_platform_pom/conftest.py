"""pytest fixtures —— 把「平台選擇 + driver 生命週期」集中管理。

平台來源(擇一):
    1. 指令參數:  pytest --platform=ios
    2. 環境變數:  PLATFORM=ios pytest
    預設 android。
"""

import os
import pytest

from driver_factory import create_driver, create_field_page


def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default=None,
        help="要測的平台: android 或 ios",
    )


def _chosen_platform(config):
    return (config.getoption("--platform") or os.getenv("PLATFORM", "android")).lower()


def pytest_configure(config):
    # 註冊自訂 marker(避免 PytestUnknownMarkWarning)
    config.addinivalue_line("markers", "android: 只在 Android 執行")
    config.addinivalue_line("markers", "ios: 只在 iOS 執行")


def pytest_runtest_setup(item):
    """平台專屬測試的自動跳過:
    測試身上若標了 android / ios,但跟目前選的平台不符,就 skip。
    沒標 platform marker 的測試(跨平台)兩邊都會跑。
    """
    chosen = _chosen_platform(item.config)
    platform_marks = {m.name for m in item.iter_markers()} & {"android", "ios"}
    if platform_marks and chosen not in platform_marks:
        pytest.skip(f"只在 {platform_marks} 執行(目前是 {chosen})")


@pytest.fixture(scope="session")
def platform(request):
    return _chosen_platform(request.config)


@pytest.fixture
def driver(platform):
    d = create_driver(platform)
    yield d
    d.quit()


@pytest.fixture
def field_page(driver, platform):
    """測試直接拿這個 —— 它已經是對應平台的 Page Object"""
    return create_field_page(driver, platform)
