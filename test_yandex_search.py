"""
UI-автотест: поиск в DuckDuckGo.
Python + Selenium WebDriver + unittest. Явные ожидания (WebDriverWait).
"""
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchTest(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--no-sandbox")
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)

    def test_duckduckgo_search(self):
        driver = self.driver
        driver.get("https://duckduckgo.com")

        search_field = self.wait.until(
            EC.visibility_of_element_located((By.ID, "searchbox_input"))
        )
        query = "Python Selenium"
        search_field.send_keys(query)
        search_field.send_keys(Keys.RETURN)

        self.wait.until(EC.title_contains(query))
        print(f"Заголовок страницы: {driver.title}")
        self.assertIn(query, driver.title)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
