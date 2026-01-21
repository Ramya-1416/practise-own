from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


# ===============================
# SAFE CLICK FUNCTION
# ===============================
def click_element(driver, locator_type, locator_value):
    wait = WebDriverWait(driver, 20)

    element = wait.until(EC.visibility_of_element_located((locator_type, locator_value)))
    driver.execute_script("arguments[0].scrollIntoView(true);", element)

    try:
        element.click()
    except:
        ActionChains(driver).move_to_element(element).click().perform()


def test_mobile_page(browserInstance):
    driver = browserInstance
    wait = WebDriverWait(driver, 20)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    # ---------- LOGIN ----------
    driver.find_element(By.ID, "username").send_keys("rahulshettyacademy")
    driver.find_element(By.NAME, "password").send_keys("learning")
    driver.find_element(By.ID, "signInBtn").click()

    # ---------- SHOP ----------
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='shop']"))).click()

    products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

    for product in products:
        product_name = product.find_element(By.XPATH, ".//h4/a").text
        if product_name == "Nokia Edge":
            product.find_element(By.XPATH, ".//button").click()
            break

    # ---------- CHECKOUT ----------
    driver.find_element(By.CSS_SELECTOR, "a.btn-primary").click()
    driver.find_element(By.CSS_SELECTOR, "button.btn-success").click()

    # ---------- COUNTRY ----------
    driver.find_element(By.ID, "country").send_keys("ind")
    wait.until(EC.presence_of_element_located((By.LINK_TEXT, "India"))).click()

    driver.find_element(By.CLASS_NAME, "checkbox-primary").click()
    driver.find_element(By.CSS_SELECTOR, "[type='submit']").click()

    # ---------- ASSERT ----------
    success_text = driver.find_element(By.CLASS_NAME, "alert-success").text
    assert "Success! Thank you!" in success_text

