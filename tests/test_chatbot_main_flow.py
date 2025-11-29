import unittest
from utils.driver_factory import DriverFactory
from utils.config import Config
from pages.chat_page import ChatPage
import time


class TestChatbotMainFlow(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("\n" + "="*50)
        print("Starting ChatbotAI Web Automation Tests")
        print("="*50 + "\n")

    def setUp(self):
        print(f"\nSetting up test: {self._testMethodName}")
        self.driver = DriverFactory.create_driver()
        self.chat_page = ChatPage(self.driver)

    def tearDown(self):
        if hasattr(self, '_outcome'):
            result = self._outcome.result
            if result.failures or result.errors:
                test_name = self._testMethodName
                self.chat_page.take_screenshot(f"error_{test_name}.png")

        print(f"Tearing down test: {self._testMethodName}")
        if self.driver:
            self.driver.quit()

    def test_chatbot_main_flow(self):
        print("\n" + "="*50)
        print("Step 1: Opening ChatbotAI website...")
        print("="*50)

        self.chat_page.open_url(Config.BASE_URL)

        current_url = self.chat_page.get_current_url()
        self.assertIn("chatbotai.com", current_url.lower())

        self.assertTrue(
            self.chat_page.is_chat_input_visible(),
            "Chat input should be visible"
        )

        self.chat_page.take_screenshot("step1_homepage_loaded.png")
        print("Step 1 Completed: Website loaded successfully\n")

        print("="*50)
        print("Step 1.5: Selecting model...")
        print("="*50)

        self.chat_page.select_model("GPT-5 Nano")
        self.chat_page.take_screenshot("step1_5_model_selected.png")
        print("Model selected successfully\n")

        print("="*50)
        print("Step 2: Sending first message...")
        print("="*50)

        time.sleep(3)
        test_message = Config.TEST_MESSAGE
        self.chat_page.send_message(test_message)

        self.chat_page.take_screenshot("step2_message_sent.png")

        self.assertTrue(
            self.chat_page.verify_message_sent(test_message),
            f"Message '{test_message}' should be visible in chat"
        )
        print(f"Message sent: {test_message}")

        response_received = self.chat_page.wait_for_ai_response(timeout=30)
        self.assertTrue(
            response_received,
            "AI response should be received"
        )
        print("AI response received")

        self.chat_page.take_screenshot("step2_ai_response.png")

        messages = self.chat_page.get_all_messages()
        print(f"Total messages in chat: {len(messages)}")

        self.assertGreaterEqual(
            len(messages),
            2,
            "Should have at least user message and AI response"
        )
        print("Step 2 Completed: Message sent and response received\n")

        print("="*50)
        print("Step 3: Sending second message...")
        print("="*50)

        second_message = "Python nedir?"
        self.chat_page.send_message(second_message)

        self.assertTrue(
            self.chat_page.verify_message_sent(second_message),
            f"Message '{second_message}' should be visible"
        )

        response_received = self.chat_page.wait_for_ai_response(timeout=30)
        self.assertTrue(
            response_received,
            f"AI response should be received for message: {second_message}"
        )

        print(f"Message sent: {second_message}")
        time.sleep(2)

        self.chat_page.take_screenshot("step3_second_message.png")

        all_messages = self.chat_page.get_all_messages()
        print(f"Total messages exchanged: {len(all_messages)}")
        self.assertGreaterEqual(
            len(all_messages),
            2,
            "Should have at least 2 messages"
        )
        print("Step 3 Completed: Second message sent successfully\n")

        print("="*50)
        print("Step 4: Verifying chat functionality...")
        print("="*50)

        self.assertTrue(
            self.chat_page.is_chat_input_visible(),
            "Chat input should still be visible"
        )
        print("Chat input is visible")

        last_message = self.chat_page.get_last_message()
        self.assertIsNotNone(last_message, "Should have a last message")
        self.assertTrue(len(last_message) > 0, "Last message should not be empty")
        print(f"Last message length: {len(last_message)} characters")

        self.chat_page.take_screenshot("chatbot_final_test.png")
        print("Step 4 Completed: Chat functionality verified\n")

        print("="*50)
        print("All Steps Completed Successfully!")
        print("="*50)


if __name__ == "__main__":
    unittest.main(verbosity=2)