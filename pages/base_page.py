from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import os, time

class BasePage:
    """
    Parent class for all Page Objects.
    Contains reusable wrappers around common Selenium actions.
    """

    def __init__(self, driver):
        self.driver  = driver
        self.wait    = WebDriverWait(driver, 15)
        self.actions = ActionChains(driver)

    # ── Navigation ────────────────────────────────────────────────────────────
    def switch_to_new_tab(self):
        """
        Switch to new tab
        """
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[1])

    def get_title(self) -> str:
        """
        Method to get the title of the page.
        Returns: page title
        """
        return self.driver.title

    def get_current_url(self) -> str:
        """
        Method to get the current url of the page.
        Returns: current url
        """
        return self.driver.current_url

    def go_back(self):
        """
        Method to go back to the previous page.
        Returns: None
        """
        self.driver.back()

    def refresh(self):
        """
        Method to refresh the page.
        Returns: None
        """
        self.driver.refresh()

    # ── Interactions ──────────────────────────────────────────────────────────
    def click(self, locator: tuple):
        """
        Method to click on a specific element.
        Returns: None
        """
        self.find_clickable(locator).click()

    def type(self, locator: tuple, text: str, clear_first: bool = True):
        """
        Method to type a specific element.
        Returns: None
        """
        element = self.find(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """
        Method to get the text of a specific element.
        Returns: text
        """
        return self.find(locator).text

    def get_attribute(self, locator: tuple, attribute: str) -> str:
        """
        Method to get the attribute of a specific element.
        Returns: attribute
        """
        return self.find(locator).get_attribute(attribute)

    def hover(self, locator: tuple):
        """
        Method to hover on a specific element.
        Returns: None
        """
        element = self.find(locator)
        self.actions.move_to_element(element).perform()

    def scroll_into_view(self, locator: tuple):
        """
        Method to scroll into view of a specific element.
        Returns: None
        """
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def js_click(self, locator: tuple):
        """
        Method to js click on a specific element.
        Returns: None
        """
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    # ── Screenshot ────────────────────────────────────────────────────────────
    def take_screenshot(self, name: str = "screenshot"):
        """
        Method to take a screenshot of the page.
        Returns: None
        """
        screenshots_dir = os.path.join(
            os.path.dirname(__file__), "..", "screenshots"
        )
        os.makedirs(screenshots_dir, exist_ok=True)
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        path = os.path.join(screenshots_dir, f"{name}_{timestamp}.png")
        self.driver.save_screenshot(path)
        return path
