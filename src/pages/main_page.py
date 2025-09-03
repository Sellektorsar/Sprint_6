import allure
from .base_page import BasePage
from locators import MainPageLocators, BasePageLocators


class MainPage(BasePage):
    @allure.step("Нажать кнопку 'Заказать' сверху")
    def click_order_top(self):
        buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        if not buttons:
            # на всякий случай проскроллим к футеру, затем вверх
            self.scroll_to_bottom()
            self.scroll_to_top()
            buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        if buttons:
            self.click_element(buttons[0])

    @allure.step("Нажать кнопку 'Заказать' снизу")
    def click_order_bottom(self):
        # проскроллим вниз, чтобы точно появился нижний блок
        self.scroll_to_bottom()
        buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        if buttons:
            self.click_element(buttons[-1])

    @allure.step("Раскрыть вопрос FAQ с индексом {index}")
    def expand_faq_item_by_index(self, index: int):
        locator = MainPageLocators.faq_question(index)
        self.scroll_to(locator)
        self.click(locator)  

    # Алиас для обратной совместимости
    def expand_faq(self, index: int):
        return self.expand_faq_item_by_index(index)

    @allure.step("Текст ответа FAQ с индексом {index}")
    def get_faq_answer_text(self, index: int) -> str:
        return self.get_text(MainPageLocators.faq_answer(index))

    def is_faq_answer_visible(self, index: int) -> bool:
        return self.is_visible(MainPageLocators.faq_answer(index))

    @allure.step("Клик по логотипу Самоката")
    def click_logo_scooter(self):
        el = self.scroll_to(BasePageLocators.LOGO_SCOOTER, timeout=15)
        self.click_element(el)

    @allure.step("Клик по логотипу Яндекса")
    def click_logo_yandex(self):
        # Переиспользуем реализацию из BasePage
        return super().click_logo_yandex()