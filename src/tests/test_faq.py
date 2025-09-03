import allure
import pytest
from pages.main_page import MainPage


@allure.feature("FAQ - Вопросы и ответы")
class TestFaq:
    @allure.title("Пункт FAQ №{index} разворачивается и показывает текст")
    @pytest.mark.parametrize("index", list(range(8)))
    def test_faq_item_expands_and_shows_text(self, driver, base_url, index):
        main = MainPage(driver)
        main.open(base_url)
        main.accept_cookies_if_present()
        main.expand_faq_item_by_index(index)
        assert main.is_faq_answer_visible(index)