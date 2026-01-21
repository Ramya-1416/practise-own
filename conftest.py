import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.wait import WebDriverWait

driver = None

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"

    )

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("--browser_name")
    service_obj = Service()
    if browser_name == "chrome":
        chrome_prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }

        options = ChromeOptions()
        options.add_experimental_option("prefs", chrome_prefs)

        # 🔥 CRITICAL: All disable-features combined in one argument
        options.add_argument(
            "--disable-features=PasswordLeakDetection,"
            "PasswordManagerOnboarding,"
            "SafetyTips,"
            "SafetyTipUI,"
            "AutofillServerCommunication,"
            "NotificationTriggers"
        )

        # Remove save password bubble
        options.add_argument("--disable-save-password-bubble")

        # OPTIONAL (you can remove for now) add this codes while working with JENKINS
        # options.add_argument("--headless=new")
        # options.add_argument("--no-sandbox")
        # options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(service=service_obj, options=options)


    elif browser_name == "firefox":
        driver = webdriver.Firefox(service=service_obj)

    driver.implicitly_wait(5)
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        # Correct fixed folder path
        reports_dir = os.path.join(os.path.dirname(__file__), "reports", "assets")
        os.makedirs(reports_dir, exist_ok=True)

        # Correct file name
        safe_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"
        file_name = os.path.join(reports_dir, safe_name)

        # Save screenshot
        driver = item.funcargs.get("browserInstance")
        driver.save_screenshot(file_name)

        # Attach to HTML
        if file_name:
            html = (
                f'<div><img src="assets/{safe_name}" '
                f'style="width:300px;height:220px;" '
                f'onclick="window.open(this.src)" /></div>'
            )
            extra.append(pytest_html.extras.html(html))

    report.extra = extra
