# 🛒 Flipkart Test Automation Framework

A robust **Selenium + Python** test automation framework built on the **Page Object Model (POM)** design pattern for end-to-end testing of the Flipkart web application.

---

## 📁 Project Structure

```
flipkart_automation/
│
├── flipkart_pom/
│   ├── driver/
│   │   └── chromedriver.exe          # ChromeDriver executable
│   │
│   ├── pages/                        # Page Object Model classes
│   │   ├── __init__.py
│   │   ├── base_page.py              # Base class for all page objects
│   │   ├── cart_page.py              # Cart page interactions
│   │   ├── home_page.py              # Home page interactions
│   │   ├── product_details_page.py   # Product details page interactions
│   │   └── search_page.py            # Search page interactions
│   │
│   ├── tests/                        # Test cases
│   │   ├── __init__.py
│   │   ├── test_login.py             # Login test cases
│   │   └── test_search.py            # Search & cart test cases
│   │
│   ├── utilities/                    # Helper utilities
│   │   ├── __init__.py
│   │   ├── config.cfg                # Configuration file (URL, credentials)
│   │   ├── PropertyLoader.py         # Reads config.cfg properties
│   │   └── webUtils.py               # Common web utility functions
│   │
│   ├── venv/                         # Python virtual environment
│   ├── reports/
│   │   └── report.html               # Pytest HTML test reports
│   │
│   ├── conftest.py                   # Pytest fixtures (driver setup/teardown)
│   ├── pytest.ini                    # Pytest configuration
│   ├── requirements.txt              # Project dependencies
│   └── README.md                     # Project documentation
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.13 | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test framework |
| pytest-html | HTML test reporting |
| Page Object Model | Design pattern |
| ChromeDriver | Chrome browser driver |

---

## ⚙️ Prerequisites

- Python 3.x installed
- Google Chrome browser installed
- ChromeDriver (matching your Chrome version) — already included in `driver/`

---

## 🚀 Setup & Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd flipkart_automation
```

### 2. Create and activate a virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration

Update `utilities/config.cfg` with your test settings:

```ini
[common info]
url = https://www.flipkart.com
username = your_email@example.com
password = your_password
browser = chrome
```

---

## ▶️ Running Tests

### Run all tests

```bash
pytest
```

### Run a specific test file

```bash
pytest tests/test_search.py
pytest tests/test_login.py
```

### Run a specific test case

```bash
pytest tests/test_search.py::TestSearch::test_addToCart
```

### Run with verbose output

```bash
pytest -v
```

### Run with HTML report

```bash
pytest --html=reports/report.html --self-contained-html
```

## 👤 Author

**Sandeep Shinde**
- GitHub: [@stshinde8485](https://github.com/stshinde8485)
- Email: stshinde8485@gmail.com

## 📄 License

This project is for educational/testing purposes only.
