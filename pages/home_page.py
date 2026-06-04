import re

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.utilities.webUtils import webUtils

class HomePage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    CROSS_ICON = (By.XPATH, "//span[@class='b3wTlE']")
    LOGIN_POPUP = (By.CSS_SELECTOR, ".q7ywiQ")
    SEARCH_BOX = (By.CSS_SELECTOR, "input[class='nw1UBF v1zwn25']")
    SEARCH_RESULT_TEXT = (By.XPATH, "//span[contains(text(),'Showing')]")
    COMPARE_CHECKBOXES = (By.XPATH, "//label[contains(.,'Add to Compare')]")
    COMPARE_TRAY_ITEMS = (By.XPATH, "//label[contains(.,'Add to Compare')]")
    PRODUCT_TITLES = (By.XPATH, "//div[@class='RG5Slk']")
    PRODUCT_PRICES = (By.XPATH, "//div[@class='hZ3P6w DeU9vF']")
    LOGIN_BUTTON = (By.XPATH, "//span[text()='Login']")

    def __init__(self, driver):
        super().__init__(driver)  # if BasePage has constructor
        self.driver = driver
        self.utils = webUtils(driver)

    # ── Actions ───────────────────────────────────────────────────────────────
    def close_login_popup(self):
        """
        Method to close login popup
        Returns:None
        """
        self.utils.click_element(self.CROSS_ICON)

    def is_login_popup_displayed(self):
        """
        Method to check if login popup displayed
        Returns: true/false
        """
        try:
            element = self.driver.find_element(*self.LOGIN_POPUP)
            return element.is_displayed()
        except NoSuchElementException:
            return False

    def search_product(self, keyword):
        """
        Method to search for product
        Returns: None
        """
        self.utils.wait_for_clickable(self.SEARCH_BOX, timeout=10)
        self.utils.send_keys(self.SEARCH_BOX, keyword)
        self.utils.press_enter(self.SEARCH_BOX)

    def get_search_result_text(self):
        """
        Method to get search result text
        Returns: Search result text
        """
        return self.utils.get_text(self.SEARCH_RESULT_TEXT)

    def verify_search_result_displayed(self, keyword):
        """
        Method to verify search result displayed
        Returns: texts
        """
        text = self.get_search_result_text()
        return keyword.lower() in text.lower()

    def select_products_by_index(self, indexes):
        """
        Method to select products by index
        Returns: None
        """
        elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.COMPARE_CHECKBOXES))
        elements = self.driver.find_elements(*self.COMPARE_CHECKBOXES)
        for i in indexes:
            elements[i].click()

    def get_compare_tray_count(self):
        """
        Method to get compare tray count
        Returns: Compare tray count
        """
        items = self.driver.find_elements(*self.COMPARE_TRAY_ITEMS)
        return len(items)>= 2

    def click_product_by_index(self, index):
        """
        Method to click product by index
        Returns: None
        """
        products = self.driver.find_elements(*self.PRODUCT_TITLES)
        if len(products) > index:
            # Scroll to product
            self.driver.execute_script("arguments[0].scrollIntoView(true);", products[index])
            self.utils.wait_for_visible(self.PRODUCT_TITLES, timeout=10)

            # Click using JS (recommended for Flipkart)
            self.driver.execute_script("arguments[0].click();", products[index])

    def get_product_price_by_index(self, index):
        """
        Method to get product price by index
        Returns: Price by index
        """
        prices = self.driver.find_elements(*self.PRODUCT_PRICES)

        if len(prices) > index:
            price_text = prices[index].text
            print("PLP Price:", price_text)
            price = re.sub(r"[^\d]", "", price_text)
            return int(price)
        else:
            raise Exception("Not enough products found")

    def click_on_login_button(self):
        """
        Method to click on login button
        """
        elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.LOGIN_BUTTON))
        self.driver.find_element(*self.LOGIN_BUTTON).click()
