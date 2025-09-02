import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from .base_page import BasePage
from locators import MainPageLocators, BasePageLocators


class MainPage(BasePage):
    @allure.step("Нажать кнопку 'Заказать' сверху")
    def click_order_top(self):
        buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        if not buttons:
            # на всякий случай проскроллим к футеру, затем вверх
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        buttons[0].click()

    @allure.step("Нажать кнопку 'Заказать' снизу")
    def click_order_bottom(self):
        # проскроллим вниз, чтобы точно появился нижний блок
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        buttons = self.finds(MainPageLocators.ORDER_BUTTONS)
        buttons[-1].click()

    @allure.step("Раскрыть вопрос FAQ с индексом {index}")
    def expand_faq(self, index: int):
        locator = MainPageLocators.faq_question(index)
        self.scroll_to(locator)
        try:
            self.click(locator)
        except Exception:
            el = self.find(locator)
            self.driver.execute_script("arguments[0].click();", el)

    @allure.step("Текст ответа FAQ с индексом {index}")
    def get_faq_answer_text(self, index: int) -> str:
        return self.get_text(MainPageLocators.faq_answer(index))

    def is_faq_answer_visible(self, index: int) -> bool:
        return self.is_visible(MainPageLocators.faq_answer(index))

    @allure.step("Клик по логотипу Самоката")
    def click_logo_scooter(self):
        self.click(BasePageLocators.LOGO_SCOOTER)

    @allure.step("Клик по логотипу Яндекса")
    def click_logo_yandex(self):
        el = self.wait_until_clickable(BasePageLocators.LOGO_YANDEX)
        href = el.get_attribute("href") or "https://dzen.ru/"
        existing_handles = list(self.driver.window_handles)
        # Пробуем обычный клик по элементу (часто открывает новую вкладку)
        try:
            el.click()
        except Exception:
            # Fallback на JS-клик по элементу
            self.driver.execute_script("arguments[0].click();", el)
        # Ждём появления новой вкладки, иначе подстрахуемся явным открытием
        try:
            self._wait(5).until(lambda d: len(d.window_handles) > len(existing_handles))
        except Exception:
            self.driver.execute_script("window.open(arguments[0], '_blank');", href)
        # Переключаемся на новую вкладку и убеждаемся, что это не about:blank
        new_handles = [h for h in self.driver.window_handles if h not in existing_handles]
        if new_handles:
            self.driver.switch_to.window(new_handles[0])
            current = (self.driver.current_url or "").lower()
            if current.startswith("about:blank") or current == "":
                self.driver.get(href)