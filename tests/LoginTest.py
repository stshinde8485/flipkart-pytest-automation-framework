from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.core import driver

# Step 1 — Define where chromedriver.exe is
CHROME_DRIVER_PATH = r"D:\flipkart_automation\flipkart_pom\driver\chromedriver.exe"

# Step 2 — Create Service object (prepares the driver, no browser yet)
service = Service(executable_path=CHROME_DRIVER_PATH)

# Step 3 — Launch Chrome browser using that service
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.implicitly_wait(10)

# Step 4 — Now use driver to control browser
driver.get("https://www.flipkart.com")
driver.implicitly_wait(10)
print("Launch flipkart successfully")

driver.find_element(By.ID,"username").send_keys("TestUser")
driver.find_element(By.ID,"password").send_keys("Password")
driver.find_element(By.LINK_TEXT, "Login").click()

print("Login successfully")

# driver quite
driver.close()
driver.quit()
