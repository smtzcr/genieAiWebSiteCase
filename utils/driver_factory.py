from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.safari.service import Service as SafariService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.safari.options import Options as SafariOptions
from utils.config import Config
import os


class DriverFactory:

    @staticmethod
    def create_driver():
        browser = Config.BROWSER.lower()

        if browser == "chrome":
            return DriverFactory._create_chrome_driver()
        elif browser == "firefox":
            return DriverFactory._create_firefox_driver()
        elif browser == "safari":
            return DriverFactory._create_safari_driver()
        else:
            raise ValueError(f"Unsupported browser: {browser}")

    @staticmethod
    def _create_chrome_driver():
        options = ChromeOptions()

        if Config.HEADLESS:
            options.add_argument("--headless")

        options.add_argument(f"--window-size={Config.WINDOW_SIZE}")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)

        driver = webdriver.Chrome(options=options)

        return DriverFactory._configure_driver(driver)

    @staticmethod
    def _create_firefox_driver():
        options = FirefoxOptions()

        if Config.HEADLESS:
            options.add_argument("--headless")

        driver = webdriver.Firefox(options=options)

        return DriverFactory._configure_driver(driver)

    @staticmethod
    def _create_safari_driver():
        options = SafariOptions()
        driver = webdriver.Safari(options=options)

        return DriverFactory._configure_driver(driver)

    @staticmethod
    def _configure_driver(driver):
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        driver.maximize_window()

        if not os.path.exists(Config.SCREENSHOT_PATH):
            os.makedirs(Config.SCREENSHOT_PATH)

        return driver
