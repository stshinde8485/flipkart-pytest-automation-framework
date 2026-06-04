from tokenize import group

import pytest
import sys, os

from flipkart_pom.pages.base_page import BasePage
from flipkart_pom.pages.cart_page import CartPage
from flipkart_pom.pages.product_details_page import ProductDetailsPage

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from flipkart_pom.utilities.webUtils import webUtils
from flipkart_pom.pages.home_page import HomePage
from flipkart_pom.pages.search_page import SearchPage

@pytest.mark.usefixtures("setup")
class TestSearch:
    """
    Test suite for the search feature.
    """
    @pytest.fixture(autouse=True)
    def _init_pages(self, setup):
        self.driver      = setup
        self.home_page   = HomePage(self.driver)
        self.search_page = SearchPage(self.driver)
        self.web_utils = webUtils(self.driver)
        self.basePage = BasePage(self.driver)
        self.product_details_page = ProductDetailsPage(self.driver)
        self.cart_page = CartPage(self.driver)

    # ── TC_SEARCH_01: Verify Search Results are displayed ───────────────────────────
    @pytest.mark.sanity
    def test_VerifySearchResultAreDisplayed(self):

        # Method to verify is Login popup displayed
        assert self.home_page.is_login_popup_displayed(),"Login popup is not displayed"

        # Method to close the login pop up
        self.home_page.close_login_popup()

        # Search product
        self.home_page.search_product("mobile")

        # Verify search result is displayed
        assert self.home_page.verify_search_result_displayed("mobile"),"search result is not displayed"

    # ── TC_SEARCH_02: Verify Added Product is Displayed On Cart Page ───────────────────────────
    @pytest.mark.smoke
    def test_VerifyAddedProductIsDisplayedOnCartPage(self):

        # Method to verify is Login popup displayed
        assert self.home_page.is_login_popup_displayed(), "Login popup is not displayed"

        # Method to close the login pop up
        self.home_page.close_login_popup()

        # Search product
        self.home_page.search_product("iphone 17")

        # Verify search result is displayed
        assert self.home_page.verify_search_result_displayed("iphone 17"), "search result is not displayed"

        # Select add to compare checkbox for 10th and 11th phone
        self.home_page.select_products_by_index([1, 5])

        # Get price of specific product
        plp_price = self.home_page.get_product_price_by_index(1)

        #Verify compare tray count
        assert self.home_page.get_compare_tray_count(),"Comparing tray count should be 1"

        # Click on product name
        self.home_page.click_product_by_index(1)
        self.basePage.switch_to_new_tab()

        # Verify Product page is displayed
        assert self.product_details_page.is_product_page_displayed(),"Product details page not displayed"

        #Click on cart icon
        self.product_details_page.click_on_cart_icon()

        # Verify product is added to the cart
        assert self.product_details_page.is_product_added_to_cart(),"product was not added to cart"

    # ── TC_SEARCH_03: Verify User Is Able to Remove Product from Cart Page ───────────────────────────
    @pytest.mark.sanity
    def test_VerifyUserIsAbleToRemoveProductFromCart(self):

        # Method to verify is Login popup displayed
        assert self.home_page.is_login_popup_displayed(), "Login popup is not displayed"

        # Method to close the login pop up
        self.home_page.close_login_popup()

        # Search product
        self.home_page.search_product("iphone 17")

        # Verify search result is displayed
        assert self.home_page.verify_search_result_displayed("iphone 17"), "search result is not displayed"

        # Select add to compare checkbox for 10th and 11th phone
        self.home_page.select_products_by_index([1, 5])

        # Get price of specific product
        plp_price = self.home_page.get_product_price_by_index(1)

        # Verify compare tray count
        assert self.home_page.get_compare_tray_count(), "Comparing tray count should be 1"

        # Click on product name
        self.home_page.click_product_by_index(1)
        self.basePage.switch_to_new_tab()

        # Verify Product page is displayed
        assert self.product_details_page.is_product_page_displayed(), "Product details page not displayed"

        # Click on cart icon
        self.product_details_page.click_on_cart_icon()

        # Verify product is added to the cart
        assert self.product_details_page.is_product_added_to_cart(), "product was not added to cart"

        # Verify Cart count
        cart_count = self.cart_page.get_cart_count()
        assert cart_count >= 1

        # Get Product price on Product details page
        pdp_price = self.product_details_page.get_product_price()

        # verify "Total Amount" displayed is the same as was displayed on the products list Page
        assert plp_price == pdp_price, "PLP and PDP price is not displayed same"

        # Now click on cart button
        self.cart_page.click_on_cart_button()

        # Verify quantity message
        product_name = self.cart_page.get_product_name()

        # Select quantity from dropdown
        self.cart_page.change_quantity(1)

        # Verify the pop-up message
        assert self.cart_page.verify_quantity_update_message(product_name,1 )

        # Verify that Remove button is displayed
        assert self.cart_page.is_remove_button_displayed(), "Remove button is not displayed"

        # Click on Remove button
        self.cart_page.click_remove_button()

        # Verify the pop-up message
        assert self.cart_page.verify_item_removed_message(), "Item removed message is not displayed"

        # Verify Missing Cart Items
        assert  self.cart_page.is_missing_cart_text_displayed(), "Missing cart text is not displayed"
        assert self.cart_page.is_login_button_displayed(), "Login button is not displayed"












