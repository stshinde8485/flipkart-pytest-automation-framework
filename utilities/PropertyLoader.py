import configparser
import os


# ── Path to config.cfg ───────────────────────────────────────────────────────
CONFIG_FILE_PATH = os.path.join(os.path.dirname(__file__), "config.cfg")


class PropertyLoader:
    """
    Reads all configuration values from config.cfg.

    config.cfg and PropertyLoader.py are both inside utilities/ folder:

        flipkart_pom/
        └── utilities/
            ├── config.cfg          ← stores all values
            └── PropertyLoader.py   ← reads all values

    Usage:
        from utilities.PropertyLoader import PropertyLoader
        config = PropertyLoader()
        url    = config.get_base_url()
    """

    def __init__(self):
        self.config = configparser.ConfigParser()
        if not os.path.exists(CONFIG_FILE_PATH):
            raise FileNotFoundError(f"config.cfg not found at: {CONFIG_FILE_PATH}")
        self.config.read(CONFIG_FILE_PATH)

# ── [url] section ─────────────────────────────────────────────────────────
    def get_base_url(self):
        """Returns the Flipkart base URL."""
        return self.config.get("url", "base_url")

    # ── [browser] section ─────────────────────────────────────────────────────
    def get_browser_name(self):
        """Returns browser name: chrome or firefox."""
        return self.config.get("browser", "browser_name")