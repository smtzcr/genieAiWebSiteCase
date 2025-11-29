from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
import time


class ChatPage(BasePage):

    CHAT_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='help']")
    SEND_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    MESSAGE_CONTAINER = (By.CSS_SELECTOR, ".message-content, [class*='message'], [class*='chat']")
    USER_MESSAGE = (By.XPATH, "//div[contains(@class, 'user') or contains(@class, 'human')]")
    AI_RESPONSE = (By.XPATH, "//div[contains(@class, 'assistant') or contains(@class, 'ai') or contains(@class, 'bot')]")
    MODEL_SELECTOR = (By.CSS_SELECTOR, "button[class*='model'], [class*='selector']")
    NEW_CHAT_BUTTON = (By.XPATH, "//button[contains(., 'New Chat')]")
    SUGGESTED_PROMPTS = (By.CSS_SELECTOR, "[class*='suggested'], [class*='prompt']")
    LOADING_INDICATOR = (By.CSS_SELECTOR, "[class*='loading'], [class*='spinner'], .animate-spin")

    CHAT_INPUT_ALT = (By.XPATH, "//textarea")
    CHAT_INPUT_ALT2 = (By.CSS_SELECTOR, "textarea")

    MESSAGE_BUBBLES = (By.CSS_SELECTOR, "div[class*='prose'], div[class*='markdown']")
    ALL_MESSAGES = (By.XPATH, "//div[contains(@class, 'message') or contains(@class, 'chat')]")

    MODEL_SEARCH_INPUT = (By.ID, "chat-sidebar-search-bar-input")
    MODEL_LIST_ITEM = (By.ID, "model-list-model-item")

    def __init__(self, driver):
        super().__init__(driver)

    def select_model(self, model_name=None):
        try:
            search_input = self.find_element(self.MODEL_SEARCH_INPUT)
            search_input.click()
            time.sleep(1)

            if model_name:
                search_input.clear()
                search_input.send_keys(model_name)
                time.sleep(1)

            model_item = self.find_element(self.MODEL_LIST_ITEM)
            model_item.click()
            time.sleep(2)
            print(f"Model selected: {model_name if model_name else 'first available'}")

        except Exception as e:
            print(f"Error selecting model: {str(e)}")
            raise

    def get_chat_input(self):
        locators = [
            self.CHAT_INPUT,
            self.CHAT_INPUT_ALT,
            self.CHAT_INPUT_ALT2
        ]

        for locator in locators:
            try:
                if self.is_element_visible(locator, timeout=5):
                    return self.find_element(locator)
            except:
                continue

        raise Exception("Could not find chat input field")

    def send_message(self, message):
        try:
            chat_input = self.get_chat_input()
            chat_input.clear()
            chat_input.send_keys(message)
            time.sleep(1)

            try:
                self.click(self.SEND_BUTTON)
            except:
                chat_input.send_keys(Keys.RETURN)

            time.sleep(2)
            print(f"Message sent: {message}")

        except Exception as e:
            print(f"Error sending message: {str(e)}")
            raise

    def wait_for_ai_response(self, timeout=30):
        try:
            time.sleep(3)
            self.wait_for_element_to_disappear(self.LOADING_INDICATOR, timeout=5)

            start_time = time.time()
            while time.time() - start_time < timeout:
                if self.is_response_received():
                    print("AI response received")
                    return True
                time.sleep(1)

            print("Timeout waiting for AI response")
            return False

        except Exception as e:
            print(f"Error waiting for response: {str(e)}")
            return False

    def is_response_received(self):
        try:
            locators = [
                self.AI_RESPONSE,
                self.MESSAGE_BUBBLES,
                self.MESSAGE_CONTAINER
            ]

            for locator in locators:
                elements = self.find_elements(locator)
                if len(elements) >= 2:
                    return True

            return False

        except:
            return False

    def get_last_message(self):
        try:
            messages = self.find_elements(self.MESSAGE_BUBBLES)
            if not messages:
                messages = self.find_elements(self.ALL_MESSAGES)

            if messages:
                return messages[-1].text
            return ""

        except Exception as e:
            print(f"Error getting last message: {str(e)}")
            return ""

    def get_all_messages(self):
        try:
            self.driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)

            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)

            messages = self.find_elements(self.MESSAGE_BUBBLES)
            if not messages:
                messages = self.find_elements(self.ALL_MESSAGES)

            return [msg.text for msg in messages if msg.text.strip()]

        except Exception as e:
            print(f"Error getting messages: {str(e)}")
            return []

    def click_new_chat(self):
        try:
            self.click(self.NEW_CHAT_BUTTON)
            time.sleep(2)
            print("Clicked New Chat button")
        except Exception as e:
            print(f"Error clicking New Chat: {str(e)}")

    def click_suggested_prompt(self, index=0):
        try:
            prompts = self.find_elements(self.SUGGESTED_PROMPTS)
            if prompts and len(prompts) > index:
                prompts[index].click()
                time.sleep(2)
                print(f"Clicked suggested prompt {index}")
        except Exception as e:
            print(f"Error clicking suggested prompt: {str(e)}")

    def is_chat_input_visible(self):
        locators = [self.CHAT_INPUT, self.CHAT_INPUT_ALT, self.CHAT_INPUT_ALT2]
        for locator in locators:
            if self.is_element_visible(locator, timeout=3):
                return True
        return False

    def verify_message_sent(self, message_text):
        try:
            all_messages = self.get_all_messages()
            for msg in all_messages:
                if message_text.lower() in msg.lower():
                    print(f"Message verified: {message_text}")
                    return True
            return False
        except:
            return False