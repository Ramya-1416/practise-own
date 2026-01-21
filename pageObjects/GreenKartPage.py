from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait


class GreenKartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        #----- locators (instance-level)-------
        self.search_box = (By.XPATH, "//input[@type='search']")
        self.products = (By.XPATH, "//div[@class='product']")
        self.cart_icon = (By.CSS_SELECTOR, "img[alt='Cart']")
        self.checkout_btn = (By.XPATH, "//button[text()='PROCEED TO CHECKOUT']")
        self.price_list = (By.CSS_SELECTOR, "tr td:nth-child(5) p")
        self.total_amount = (By.CLASS_NAME, "totAmt")
        self.promo_code = (By.CLASS_NAME, "promoCode")
        self.promo_btn = (By.CLASS_NAME, "promoBtn")
        self.promo_info = (By.CSS_SELECTOR, ".promoInfo")
        self.discount_amount = (By.CLASS_NAME, "discountAmt")
        self.place_order_btn = (By.XPATH, "(//button[normalize-space()='Place Order'])[1]")
        self.country_dropdown = (By.TAG_NAME, "select")
        self.agree_checkbox = (By.CLASS_NAME, "chkAgree")
        self.proceed_btn = (By.XPATH, "//button[normalize-space()='Proceed']")

        # -------- actions --------

    def search_product(self, text):
        self.driver.find_element(*self.search_box).send_keys(text)

    def get_products_count(self):
        return len(self.driver.find_elements(*self.products))

    def add_all_products_to_cart(self):
        products = self.driver.find_elements(*self.products)
        for product in products:
            product.find_element(By.XPATH, ".//div/button").click()

    def proceed_to_checkout(self):
        self.driver.find_element(*self.cart_icon).click()
        self.driver.find_element(*self.checkout_btn).click()

    def calculate_sum_of_prices(self):
        prices = self.driver.find_elements(*self.price_list)
        total = 0
        for price in prices:
            total += int(price.text)
        return total

    def get_total_amount(self):
        return int(self.driver.find_element(*self.total_amount).text)

    def apply_promo_code(self, code):
        self.driver.find_element(*self.promo_code).send_keys(code)
        self.driver.find_element(*self.promo_btn).click()
        self.wait.until(EC.presence_of_element_located(self.promo_info))

    def get_discount_amount(self):
        return float(self.driver.find_element(*self.discount_amount).text)

    def place_order(self, country):
        self.driver.find_element(*self.place_order_btn).click()
        dropdown = Select(self.driver.find_element(*self.country_dropdown))
        dropdown.select_by_visible_text(country)
        self.driver.find_element(*self.agree_checkbox).click()
        self.driver.find_element(*self.proceed_btn).click()
