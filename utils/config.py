"""
Configuration settings for ChatbotAI web automation
"""

class Config:
    # Base URL
    BASE_URL = "https://chatbotai.com/"

    # Browser settings
    BROWSER = "chrome"  # chrome, firefox, safari
    HEADLESS = False
    WINDOW_SIZE = "1920,1080"

    # Timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30

    # Test data
    TEST_MESSAGE = "Merhaba, nasılsın?"

    # Screenshot settings
    SCREENSHOT_ON_FAILURE = True
    SCREENSHOT_PATH = "screenshots/"