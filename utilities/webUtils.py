import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (TimeoutException,NoSuchElementException,ElementNotVisibleException,ElementClickInterceptedException,StaleElementReferenceException)

class webUtils:
    """
    Common utility class for all reusable Selenium methods.

    Contains:
        1. Static Wait
        2. Implicit Wait
        3. Explicit Wait  (visible / clickable / present / invisible / url)
        4. Fluent Wait
        5. Find Element   (by ID / Name / XPath / CSS / Class / Tag / LinkText)
        6. Click Actions  (click / double click / right click / js click)
        7. Input Actions  (send_keys / clear_and_type / get_text / get_attribute)

    Usage:
        from utilities.SeleniumUtils import SeleniumUtils
        utils = SeleniumUtils(self.driver)

        utils.static_wait(2)
        utils.click_element((By.ID, "submit"))
        utils.find_by_xpath("//input[@name='q']")
    """

    def __init__(self, driver):
        self.driver  = driver
        self.actions = ActionChains(driver)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 1 — STATIC WAIT
    # ══════════════════════════════════════════════════════════════════════════
    def wait_until(self, seconds):
        """
        Hard pause for fixed seconds. Use only when necessary.

        Example:
            utils.static_wait(3)
        """
        print(f"[StaticWait] Pausing for {seconds}s...")
        time.sleep(seconds)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 2 — IMPLICIT WAIT
    # ══════════════════════════════════════════════════════════════════════════
    def implicit_wait(self, seconds=10):
        """
        Sets implicit wait globally on driver.
        Call once after driver creation.

        Example:
            utils.implicit_wait(10)
        """
        print(f"[ImplicitWait] Set globally to {seconds}s")
        self.driver.implicitly_wait(seconds)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 3 — EXPLICIT WAIT
    # ══════════════════════════════════════════════════════════════════════════
    def wait_for_visible(self, locator, timeout=10):
        """
        Waits until element is visible on page.

        Example:
            utils.wait_for_visible((By.ID, "email"))
        """
        try:
            print(f"[ExplicitWait] Waiting visible: {locator}")
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            print(f"[ExplicitWait] Timeout! Not visible: {locator}")
            raise

    def wait_for_clickable(self, locator, timeout=10):
        """
        Waits until element is clickable.

        Example:
            utils.wait_for_clickable((By.XPATH, "//button[@type='submit']"))
        """
        try:
            print(f"[ExplicitWait] Waiting clickable: {locator}")
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            print(f"[ExplicitWait] Timeout! Not clickable: {locator}")
            raise

    def wait_for_present(self, locator, timeout=10):
        """
        Waits until element is present in DOM (may not be visible).

        Example:
            utils.wait_for_present((By.NAME, "q"))
        """
        try:
            print(f"[ExplicitWait] Waiting present in DOM: {locator}")
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            print(f"[ExplicitWait] Timeout! Not in DOM: {locator}")
            raise

    def wait_for_invisible(self, locator, timeout=10):
        """
        Waits until element disappears (loader, popup).

        Example:
            utils.wait_for_invisible((By.CLASS_NAME, "loader"))
        """
        try:
            print(f"[ExplicitWait] Waiting to disappear: {locator}")
            return WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
        except TimeoutException:
            print(f"[ExplicitWait] Timeout! Still visible: {locator}")
            raise

    def wait_for_url_contains(self, text, timeout=10):
        """
        Waits until current URL contains given text.

        Example:
            utils.wait_for_url_contains("search")
        """
        try:
            print(f"[ExplicitWait] Waiting URL contains: '{text}'")
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(text)
            )
        except TimeoutException:
            print(f"[ExplicitWait] Timeout! URL missing: '{text}'")
            raise

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 4 — FLUENT WAIT
    # ══════════════════════════════════════════════════════════════════════════
    def fluent_wait(self, locator, timeout=20, poll=2):
        """
        Polls for element at regular intervals, ignores common exceptions.

        Args:
            locator (tuple): element locator
            timeout (int)  : max wait in seconds. Default = 20
            poll    (int)  : polling interval in seconds. Default = 2

        Example:
            utils.fluent_wait((By.ID, "product-list"), timeout=20, poll=2)
        """
        try:
            print(f"[FluentWait] {locator} | timeout={timeout}s | poll={poll}s")
            return (
                WebDriverWait(
                    self.driver,
                    timeout=timeout,
                    poll_frequency=poll,
                    ignored_exceptions=[
                        NoSuchElementException,
                        ElementNotVisibleException,
                        ElementClickInterceptedException,
                        StaleElementReferenceException,
                    ]
                )
                .until(EC.visibility_of_element_located(locator))
            )
        except TimeoutException:
            print(f"[FluentWait] Timeout after {timeout}s: {locator}")
            raise

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 5 — FIND ELEMENT BY ALL LOCATOR STRATEGIES
    # ══════════════════════════════════════════════════════════════════════════
    def find_by_id(self, value):
        """
        Find element by ID.

        Example:
            utils.find_by_id("email")
        """
        print(f"[FindElement] By ID: {value}")
        return self.driver.find_element(By.ID, value)

    def find_by_name(self, value):
        """
        Find element by Name attribute.

        Example:
            utils.find_by_name("q")   # Flipkart search box
        """
        print(f"[FindElement] By Name: {value}")
        return self.driver.find_element(By.NAME, value)

    def find_by_xpath(self, value):
        """
        Find element by XPath.

        Example:
            utils.find_by_xpath("//button[@type='submit']")
        """
        print(f"[FindElement] By XPath: {value}")
        return self.driver.find_element(By.XPATH, value)

    def find_by_css(self, value):
        """
        Find element by CSS Selector.

        Example:
            utils.find_by_css("button._2KpZ6l")
        """
        print(f"[FindElement] By CSS: {value}")
        return self.driver.find_element(By.CSS_SELECTOR, value)

    def find_by_class(self, value):
        """
        Find element by Class Name.

        Example:
            utils.find_by_class("_2KpZ6l")
        """
        print(f"[FindElement] By Class: {value}")
        return self.driver.find_element(By.CLASS_NAME, value)

    def find_by_tag(self, value):
        """
        Find element by Tag Name.

        Example:
            utils.find_by_tag("input")
        """
        print(f"[FindElement] By Tag: {value}")
        return self.driver.find_element(By.TAG_NAME, value)

    def find_by_link_text(self, value):
        """
        Find element by exact Link Text.

        Example:
            utils.find_by_link_text("Become a Seller")
        """
        print(f"[FindElement] By LinkText: {value}")
        return self.driver.find_element(By.LINK_TEXT, value)

    def find_by_partial_link_text(self, value):
        """
        Find element by partial Link Text.

        Example:
            utils.find_by_partial_link_text("Seller")
        """
        print(f"[FindElement] By PartialLinkText: {value}")
        return self.driver.find_element(By.PARTIAL_LINK_TEXT, value)

    def find_all_by_xpath(self, value):
        """
        Find ALL elements matching XPath. Returns list.

        Example:
            products = utils.find_all_by_xpath("//div[@class='_1AtVbE']")
        """
        print(f"[FindElements] All by XPath: {value}")
        return self.driver.find_elements(By.XPATH, value)

    def find_all_by_css(self, value):
        """
        Find ALL elements matching CSS selector. Returns list.

        Example:
            items = utils.find_all_by_css("div._1AtVbE")
        """
        print(f"[FindElements] All by CSS: {value}")
        return self.driver.find_elements(By.CSS_SELECTOR, value)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 6 — CLICK ACTIONS
    # ══════════════════════════════════════════════════════════════════════════
    def click_element(self, locator, timeout=10):
        """
        Waits for element to be clickable then clicks it.

        Example:
            utils.click_element((By.XPATH, "//button[@type='submit']"))
        """
        element = self.wait_for_clickable(locator, timeout)

        self.driver.execute_script("arguments[0].click();", element)

    def double_click(self, locator, timeout=10):
        """
        Performs double click on element.

        Example:
            utils.double_click((By.ID, "product-image"))
        """
        print(f"[DoubleClick] Double clicking: {locator}")
        element = self.wait_for_visible(locator, timeout)
        self.actions.double_click(element).perform()

    def right_click(self, locator, timeout=10):
        """
        Performs right click (context click) on element.

        Example:
            utils.right_click((By.ID, "item"))
        """
        print(f"[RightClick] Right clicking: {locator}")
        element = self.wait_for_visible(locator, timeout)
        self.actions.context_click(element).perform()

    def js_click(self, locator, timeout=10):
        """
        Clicks element using JavaScript.
        Use when normal click is intercepted by overlay.

        Example:
            utils.js_click((By.ID, "submit"))
        """
        print(f"[JSClick] JavaScript click: {locator}")
        element = self.wait_for_present(locator, timeout)
        self.driver.execute_script("arguments[0].click();", element)

    def hover(self, locator, timeout=10):
        """
        Moves mouse over element (hover).

        Example:
            utils.hover((By.LINK_TEXT, "Electronics"))
        """
        print(f"[Hover] Hovering over: {locator}")
        element = self.wait_for_visible(locator, timeout)
        self.actions.move_to_element(element).perform()

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 7 — INPUT / TEXT ACTIONS
    # ══════════════════════════════════════════════════════════════════════════
    def send_keys(self, locator, text, timeout=10):
        """
        Clears field and types text into input element.

        Example:
            utils.send_keys((By.NAME, "q"), "Apple MacBook")
        """
        print(f"[SendKeys] Typing '{text}' into: {locator}")
        element = self.wait_for_visible(locator, timeout)
        element.clear()
        element.send_keys(text)

    def press_enter(self, locator, timeout=10):
        """
        Presses ENTER key on element.

        Example:
            utils.press_enter((By.NAME, "q"))
        """
        print(f"[PressEnter] Pressing ENTER on: {locator}")
        element = self.wait_for_visible(locator, timeout)
        element.send_keys(Keys.ENTER)

    def get_text(self, locator, timeout=10):
        """
        Returns visible text of element.

        Example:
            title = utils.get_text((By.CSS_SELECTOR, "span.B_NuCI"))
        """
        print(f"[GetText] Getting text of: {locator}")
        return self.wait_for_visible(locator, timeout).text

    def get_attribute(self, locator, attribute, timeout=10):
        """
        Returns value of given attribute of element.

        Example:
            href = utils.get_attribute((By.TAG_NAME, "a"), "href")
        """
        print(f"[GetAttribute] '{attribute}' of: {locator}")
        return self.wait_for_visible(locator, timeout).get_attribute(attribute)

    def is_displayed(self, locator, timeout=10):
        """
        Returns True if element is visible, False if not found.

        Example:
            if utils.is_displayed((By.CLASS_NAME, "error")):
                print("Error shown")
        """
        try:
            return self.wait_for_visible(locator, timeout).is_displayed()
        except TimeoutException:
            return False

    def is_enabled(self, locator, timeout=5):
        """
        Returns True if element is enabled (e.g. button not disabled).

        Example:
            utils.is_enabled((By.ID, "submit"))
        """
        try:
            return self.wait_for_visible(locator, timeout).is_enabled()
        except TimeoutException:
            return False

    def scroll_to_element(self, locator, timeout=10):
        """
        Scrolls page until element is in view.

        Example:
            utils.scroll_to_element((By.ID, "footer"))
        """
        print(f"[Scroll] Scrolling to: {locator}")
        element = self.wait_for_present(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
