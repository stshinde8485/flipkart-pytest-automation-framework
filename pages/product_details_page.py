import re

from selenium.webdriver.common.by import By
from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.utilities.webUtils import webUtils
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductDetailsPage(BasePage):
    """Page Object for individual product detail pages."""

    # ── Locators ──────────────────────────────────────────────────────────────
    PAGE_TITLE =(By.XPATH, "//a[text()='Home']")
    CART_ICON = (By.XPATH, "//div[@class='css-g5y9jx']//div[@class='css-g5y9jx'][@style='transform: translateY(0px) scale(1);']")
    GREEN_TICK_ICON = (By.XPATH, "//*[local-name()='g'][contains(@clip-path,'AddedToCart_a')]")
    PDP_PRICE = (By.XPATH, "//div[@class='v1zwn21l v1zwn20 _1psv1zeb9 _1psv1ze0']")


    def __init__(self, driver):
        self.driver = driver
        self.utils = webUtils(driver)

    # ── Actions ───────────────────────────────────────────────────────────────
    def is_product_page_displayed(self):
        """
        Method to verify is Product Page displayed.
        Returns True or False.
        """
        return self.utils.is_displayed(self.PAGE_TITLE)

    def click_on_cart_icon(self):
        """
        Method to click on cart icon.
        Returns: None
        """
        self.utils.wait_for_clickable(self.CART_ICON)
        self.utils.js_click(self.CART_ICON)

    def is_product_added_to_cart(self):
        """
        Method to verify if product is added to cart.
        Returns True or False.
        """
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.GREEN_TICK_ICON)
            )
            return True
        except:
            return False

    def get_product_price(self):
        """
        Method to get product price.
        Returns: None
        """
        price_text = self.utils.get_text(self.PDP_PRICE)
        print("PDP Price:", price_text)
        price = re.sub(r"[^\d]", "", price_text)
        return int(price)

