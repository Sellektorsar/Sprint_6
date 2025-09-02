from selenium.webdriver.common.by import By


class MainPageLocators:
    # Вопросы-ответы (FAQ)
    @staticmethod
    def faq_question(index: int):
        return (By.ID, f"accordion__heading-{index}")

    @staticmethod
    def faq_answer(index: int):
        return (By.ID, f"accordion__panel-{index}")

    # Кнопки "Заказать" на главной странице
    ORDER_BUTTONS = (By.XPATH, "//button[normalize-space(text())='Заказать']")