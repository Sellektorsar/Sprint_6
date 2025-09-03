from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Шаг 1 — личные данные
    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_SUGGEST_FIRST = (By.XPATH, "(//div[contains(@class,'select-search')]//li[not(contains(@class,'is-hidden'))])[1] | (//li[@data-value])[1]")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space(text())='Далее']")

    # Шаг 2 — параметры аренды
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENT_DROPDOWN = (By.XPATH, "//div[contains(@class,'Dropdown-root')]//div[contains(@class,'Dropdown-control')]")

    @staticmethod
    def rent_option(text: str):
        return (By.XPATH, f"//div[contains(@class,'Dropdown-menu')]//div[normalize-space(text())='{text}']")

    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")

    # Отправка заказа
    ORDER_SUBMIT = (By.XPATH, "//button[normalize-space(text())='Заказать']")

    # Модальные окна
    CONFIRM_YES = (By.XPATH, "//button[normalize-space(.)='Да']")
    SUCCESS_HEADER = (By.XPATH, "//div[contains(@class,'Order_ModalHeader') and contains(.,'Заказ оформлен')]")