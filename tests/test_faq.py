import allure
import pytest
from pages.main_page import MainPage


@allure.feature("FAQ - Вопросы о важном")
@pytest.mark.parametrize("index", list(range(8)))
def test_faq_item_expands_and_shows_text(driver, base_url, index):
    page = MainPage(driver)
    page.open(base_url)
    page.accept_cookies_if_present()

    page.expand_faq(index)

    with allure.step("Проверяем, что ответ виден и содержит текст"):
        assert page.is_faq_answer_visible(index), f"Ответ на вопрос {index} не отобразился"
        text = page.get_faq_answer_text(index)
        assert text and text.strip(), f"Ответ на вопрос {index} пустой"