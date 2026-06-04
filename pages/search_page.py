from selenium.webdriver.common.by import By
from flipkart_pom.pages.base_page import BasePage


class SearchPage(BasePage):
    """Page Object for /search"""

    # ── Locators ──────────────────────────────────────────────────────────────
    SEARCH_INPUT       = (By.ID,  "q")
    SEARCH_BUTTON      = (By.CSS_SELECTOR, "button.search-button")
    PRODUCT_ITEMS      = (By.CSS_SELECTOR, ".product-item")
    PRODUCT_NAMES      = (By.CSS_SELECTOR, ".product-title a")
    NO_RESULTS_MSG     = (By.CSS_SELECTOR, ".no-result")
    ADVANCED_SEARCH    = (By.ID,  "advs")
    SEARCH_IN_DESC     = (By.ID,  "isc")

    # ── Actions ───────────────────────────────────────────────────────────────
    def search(self, keyword: str):
        self.type(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def get_product_names(self) -> list[str]:
        elements = self.find_all(self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_product_count(self) -> int:
        return len(self.find_all(self.PRODUCT_ITEMS))

    def get_no_result_message(self) -> str:
        return self.get_text(self.NO_RESULTS_MSG)

    def click_product(self, index: int = 0):
        products = self.find_all(self.PRODUCT_NAMES)
        products[index].click()
