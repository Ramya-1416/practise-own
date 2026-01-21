import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_flight_booking(browserInstance):
    driver = browserInstance
    wait = WebDriverWait(driver, 10)
    driver.get("https://rahulshettyacademy.com/dropdownsPractise/#search.aspx?mode=search")

 #--- type country name ---------

    driver.find_element(By.ID, "autosuggest").send_keys("ind")
    time.sleep(2)

    countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
    print(len(countries))

    for country in countries:
        if country.text == "India":
            country.click()
            break


    # -------- FROM: Bengaluru --------
    wait.until(EC.element_to_be_clickable(
        (By.ID, "ctl00_mainContent_ddl_originStation1_CTXT"))
    ).click()

    driver.find_element(By.XPATH, "//a[@value='BLR']").click()

    # -------- TO: Goa --------
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//div[@id='glsctl00_mainContent_ddl_destinationStation1_CTNR']//a[@value='GOI']"))
    ).click()

    # ---------- OPEN CALENDAR ----------
    driver.find_element(By.ID, "ctl00_mainContent_view_date1").click()

    # ---------- MOVE TO JANUARY 2026 ----------
    while True:
        month_year = driver.find_element(By.CLASS_NAME, "ui-datepicker-title").text
        if "January" in month_year and "2026" in month_year:
            break
        driver.find_element(By.CLASS_NAME, "ui-datepicker-next").click()
        time.sleep(0.5)

    # ---------- SELECT 17 ----------
    driver.find_element(By.XPATH, "//a[text()='17']").click()

    # ---------- ASSERTION ----------
    search_btn = driver.find_element(By.ID, "ctl00_mainContent_btn_FindFlights")
    assert search_btn.is_enabled()

    # ---------- SEARCH ----------
    search_btn.click()
