from selenium.webdriver.common.by import By

from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.utilities.webUtils import webUtils


class LoginPage(BasePage):
    """Page Object for /login"""
    # ── Locators ──────────────────────────────────────────────────────────────
    LOGIN_PAGE = (By.CLASS_NAME, "iq0fCx")


    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.utils = webUtils(driver)

    # ── Actions ───────────────────────────────────────────────────────────────
    def VerifyLoingPageIsDisplayed(self):
        """
        Method to verify if the login page is displayed
        Returns: true if login page is displayed
        """
        return self.driver.find_element(*self.LOGIN_PAGE).is_displayed()