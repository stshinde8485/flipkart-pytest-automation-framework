import time

import pytest
import sys, os

from flipkart_pom.pages.LoginPage import LoginPage
from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.pages.cart_page import CartPage
from flipkart_pom.pages.product_details_page import ProductDetailsPage
from flipkart_pom.pages.search_page import SearchPage
from flipkart_pom.utilities.webUtils import webUtils

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from flipkart_pom.pages.home_page import HomePage

@pytest.mark.usefixtures("setup")
class TestLogin:
    """
    Test suite for login functionality.
    SETUP  → handled by class-scoped `setup` fixture in conftest.py
    TEARDOWN → handled automatically after all tests in class finish
    """

    @pytest.fixture(autouse=True)
    def _init_pages(self, setup):
        self.driver     = setup
        self.home_page  = HomePage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.web_utils = webUtils(self.driver)
        self.basePage = BasePage(self.driver)
        self.product_details_page = ProductDetailsPage(self.driver)
        self.cart_page = CartPage(self.driver)
        self.login_page = LoginPage(self.driver)

    # ── TC_SEARCH_01: Verify user is launch application successfully ───────────────────────────
    @pytest.mark.sanity
    def test_VerifyUserIsAbleToLaunchApplicationSuccessfully(self):

        # Method to verify is Login popup displayed
        assert self.home_page.is_login_popup_displayed(), "Login popup is not displayed"

        # Method to close the login pop up
        assert self.home_page.is_login_popup_displayed(), "Login popup is not displayed"
        self.home_page.close_login_popup()

    # ── TC_SEARCH_02: Verify user is Navigates to Login Page on clicking Login button ───────────────────────────
    @pytest.mark.sanity
    def test_VerifyUserIsNavigatesToLoginPageOnClickingLoginButton(self):

        # Method to verify is Login popup displayed
        assert self.home_page.is_login_popup_displayed(), "Login popup is not displayed"

        # Method to close the login pop up
        assert self.home_page.is_login_popup_displayed(),"Login popup is not displayed"
        self.home_page.close_login_popup()

        # Click on Login button
        self.home_page.click_on_login_button()

        # Verify User is Navigating to Login Page
        assert self.login_page.VerifyLoingPageIsDisplayed(), "Login popup is not displayed"

