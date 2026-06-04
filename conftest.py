import pytest
import os
import sys
import time

from flipkart_pom.utilities.PropertyLoader import PropertyLoader

# ── Add project root to sys.path ──────────────────────────────────────────────
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# ── Load config ───────────────────────────────────────────────────────────────
config   = PropertyLoader()
BASE_URL = config.get_base_url()


# ── CLI option: choose browser ────────────────────────────────────────────────
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser: chrome | firefox | edge",
    )


# ── Browser name fixture ──────────────────────────────────────────────────────
@pytest.fixture(scope="class")
def browser(request):
    return request.config.getoption("--browser").lower()


# ════════════════════════════════════════════════════════════════════════════════
# SETUP  (class-scoped — one browser instance per test class)
# TEARDOWN runs automatically after yield
# ════════════════════════════════════════════════════════════════════════════════
@pytest.fixture(scope="function")
def setup(request, browser):

    # ── SETUP ─────────────────────────────────────────────────────────────────
    driver = _create_driver(browser)
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(BASE_URL)
    request.cls.driver = driver
    yield driver

    # ── TEARDOWN ──────────────────────────────────────────────────────────────
    driver.quit()


# ════════════════════════════════════════════════════════════════════════════════
# SCREENSHOT ON FAILURE
# Automatically captures screenshot when any test fails
# Saved to: reports/screenshots/<test_name>_<timestamp>.png
# ════════════════════════════════════════════════════════════════════════════════
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = getattr(item.cls, "driver", None) if item.cls else None
        if driver:
            screenshots_dir = os.path.join(ROOT_DIR, "reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = time.strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            path = os.path.join(screenshots_dir, screenshot_name)

            driver.save_screenshot(path)
            print(f"\n[Screenshot] Saved at: {path}")


# ── Internal: create WebDriver ────────────────────────────────────────────────
def _create_driver(browser: str):
    if browser == config.get_browser_name():
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-blink-features=AutomationControlled")
        # options.add_argument("--headless")  # uncomment to run without UI

        # ✅ Selenium 4.6+ manages chromedriver automatically — no path needed
        driver = webdriver.Chrome(options=options)

        # ── Hide automation flag from Flipkart's JS detection ─────────────────
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        })
        return driver

    elif browser == "firefox":
        raise ValueError("Firefox not configured.")

    elif browser == "edge":
        raise ValueError("Edge not configured.")

    else:
        raise ValueError(f"Unknown browser '{browser}'. Use: chrome | firefox | edge")