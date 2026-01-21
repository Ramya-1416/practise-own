import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from pageObjects.GreenKartPage import GreenKartPage


@pytest.mark.smoke
def test_greenkart_page(browserInstance):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    greenkart = GreenKartPage(driver)


#---Search--------
    greenkart.search_product("ra")
    assert greenkart.get_products_count() > 4

#----Add to Cart -----
    greenkart.add_all_products_to_cart()
    greenkart.proceed_to_checkout()

    #----price validation-----
    total = greenkart.calculate_sum_of_prices()
    actual_total = greenkart.get_total_amount()
    assert total == actual_total

# ---------- PROMO CODE ----------
    greenkart.apply_promo_code("rahulshettyacademy")
    assert actual_total > greenkart.get_discount_amount()

# ---------- Place Order ----------
    greenkart.place_order("Germany")
















