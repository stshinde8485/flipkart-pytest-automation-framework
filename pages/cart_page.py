from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.utilities.webUtils import webUtils


class CartPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    CART_COUNT = (By.XPATH, "//span[@class='m2YAMv']")
    CART_BUTTON = (By.XPATH, "//a[contains(@href,'cart')]")
    QTY_DROPDOWN = (By.XPATH, "//div[@class='css-g5y9jx r-13awgt0 r-18u37iz r-15ysp7h r-1awozwy r-1777fci']")
    QTY_OPTION = (By.XPATH, "//div[@class='css-146c3p1 r-op4f77 r-1et8rh5 r-1b43r93']")
    PRODUCT_NAME = (By.XPATH, "//div[@class='css-146c3p1 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-1iln25a r-cqee49 r-1et8rh5 r-ubezar']")
    REMOVE_BUTTON = (By.XPATH, "//div[text()='Remove']")
    REMOVE_TOAST = (By.XPATH, "//span[text()='Item removed from cart']")
    MISSING_CART_TEXT = (By.XPATH, "//div[contains(text(),'Missing Cart items')]")
    LOGIN_BUTTON = (By.XPATH, "//div[text()='Login']")
    CONTINUE_SHOPPING_BUTTON = (By.XPATH, "//div[text()='Continue Shopping ']")

    def __init__(self, driver):
        super().__init__(driver)
        self.utils = webUtils(driver)

# ── Actions ───────────────────────────────────────────────────────────────
    def get_cart_count(self):
        """
        Method to get cart count
        Returns: visible text of element.
        """
        return int(self.utils.get_text(self.CART_COUNT))

    def click_on_cart_button(self):
        """
        Method to click on cart button
        Returns: None
        """
        self.utils.js_click(self.CART_BUTTON)

    def change_quantity(self, qty):
        """
        Method to change quantity
        """
        # Click dropdown
        self.utils.wait_until(2)
        self.utils.click_element(self.QTY_DROPDOWN)

        # Select value
        option_locator = (By.XPATH, f"//div[contains(@class,'css-146c3p1') and normalize-space()='{qty}']")
        element = WebDriverWait(self.utils.driver, 10).until(
            EC.visibility_of_element_located(option_locator))
        element.click()

    # ── Step 1: Get product name from cart ────────────────────────────────

    def get_product_name(self):
        """
        Reads and returns the product name displayed in cart.

        Returns:
            str: product name e.g. 'IQOO Z10X 5G (Ultramarine, 128 GB)'
        """
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.PRODUCT_NAME)
            )
            product_name = element.text.strip()
            print(f"[CartPage] Product name: '{product_name}'")
            return product_name

        except TimeoutException:
            print("[CartPage] ❌ Product name not found")
            return None

    def verify_quantity_update_message(self, product_name, qty):
        """
        Method to verify if product quantity is updated or not.
        Returns:
        """
        dynamic_locator = (By.XPATH,f"//span[contains(@class,'delyj6') and contains(text(),'QUANTITY') and contains(text(),'{qty}')]")
        print("Dynamic XPath:", dynamic_locator)
        msg_element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(dynamic_locator))
        print("Toast message found:", msg_element.text)
        actual_msg = msg_element.text.strip()
        print("Actual message:", actual_msg)
        expected_msg = f"You've changed '{product_name}' QUANTITY to '{qty}'"
        print("Expected message:", expected_msg)
        return actual_msg == f"You've changed '{product_name}' QUANTITY to '{qty}'"


    def is_remove_button_displayed(self):
        """
        Method to check if Remove button is displayed
        Returns: True/False
        """
        try:
            element = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.XPATH, "//div[text()='Remove']"))
            )
            return element.is_displayed()
        except TimeoutException:
            return False

    def click_remove_button(self):
        """
        Method to click on Remove button
        Returns: None
        """
        self.utils.wait_until(2)
        self.utils.click_element(self.REMOVE_BUTTON)
        remove_btn = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//div[text()='Remove']")))
        # Use JS click (Flipkart UI fix)
        self.driver.execute_script("arguments[0].click();", remove_btn)

    def verify_item_removed_message(self):
        """
        Method to verify if product quantity is removed or not.
        Returns: None
        """
        try:
            WebDriverWait(self.driver, 10).until(
                EC.text_to_be_present_in_element(self.REMOVE_TOAST, "Item removed")
            )

            msg = self.driver.find_element(*self.REMOVE_TOAST).text
            print("Toast message:", msg)

            return True

        except Exception as e:
            print("Toast not found:", str(e))
            return False

    def is_missing_cart_text_displayed(self):
        """
        Method to check if product quantity is removed or not.
        Returns: True/False
        """
        self.utils.wait_until(2)
        element = self.driver.find_element(*self.MISSING_CART_TEXT)
        return element.is_displayed()

    def is_login_button_displayed(self):
        """
        Method to check if login button is displayed
        Returns: True/False
        """
        element = self.driver.find_element(*self.LOGIN_BUTTON)
        return element.is_displayed()

    def is_continue_shopping_displayed(self):
        """
        Method to check if continue shopping button is displayed
        Returns: True/False
        """
        element = self.driver.find_element(*self.CONTINUE_SHOPPING_BUTTON)
        return element.is_displayed()
