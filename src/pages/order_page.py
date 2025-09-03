import allure
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, WebDriverException
from .base_page import BasePage
from locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step("Заполнить данные пользователя: {first_name} {last_name}, {address}, {metro}, {phone}")
    def fill_personal_info(self, first_name: str, last_name: str, address: str, metro: str, phone: str):
        self.input_text(OrderPageLocators.FIRST_NAME, first_name)
        self.input_text(OrderPageLocators.LAST_NAME, last_name)
        self.input_text(OrderPageLocators.ADDRESS, address)
        self.input_text(OrderPageLocators.METRO, metro, clear=True)
        # Выбираем первую подсказку
        try:
            self.wait_until_visible(OrderPageLocators.METRO_SUGGEST_FIRST).click()
        except Exception:
            # Альтернатива через клавиши
            self.find(OrderPageLocators.METRO).send_keys(Keys.ARROW_DOWN, Keys.ENTER)
        self.input_text(OrderPageLocators.PHONE, phone)

    @allure.step("Перейти на следующий шаг оформления заказа")
    def go_next(self):
        self.click(OrderPageLocators.NEXT_BUTTON)
        # убедимся, что открылся шаг 2
        self.wait_until_visible(OrderPageLocators.DELIVERY_DATE, timeout=15)

    @allure.step("Заполнить данные аренды: дата {date}, срок '{duration}', цвет {color}")
    def fill_rent_info(self, date: str, duration: str, color: str, comment: str = ""):
        # Дата
        self.click(OrderPageLocators.DELIVERY_DATE)
        self.input_text(OrderPageLocators.DELIVERY_DATE, date, clear=True)
        self.find(OrderPageLocators.DELIVERY_DATE).send_keys(Keys.ENTER)

        # Срок аренды
        self.click(OrderPageLocators.RENT_DROPDOWN)
        self.click(OrderPageLocators.rent_option(duration))

        # Цвет
        color = (color or "").lower()
        if "black" in color or "чёр" in color or "чер" in color:
            self.click(OrderPageLocators.COLOR_BLACK)
        if "grey" in color or "сер" in color:
            self.click(OrderPageLocators.COLOR_GREY)

        # Комментарий
        if comment:
            self.input_text(OrderPageLocators.COMMENT, comment)

    @allure.step("Отправить заказ")
    def submit_order(self):
        # Найдём все кнопки "Заказать" на странице и кликнем по последней видимой (на форме шага 2)
        buttons = self.finds(OrderPageLocators.ORDER_SUBMIT, timeout=10)
        if buttons:
            target = None
            for el in buttons:
                if el.is_displayed():
                    target = el
            target = target or buttons[-1]
            try:
                self.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)
                target.click()
            except WebDriverException:
                # Фоллбек через JS-метод клика, если обычный клик не сработал из-за перекрытия/анимации
                self.execute_script("arguments[0].click();", target)
        else:
            # на крайний случай используем базовый клик по локатору
            self.scroll_to(OrderPageLocators.ORDER_SUBMIT)
            self.click(OrderPageLocators.ORDER_SUBMIT)

    @allure.step("Подтвердить заказ в модалке")
    def confirm_order(self):
        # подтверждаем с запасом ожидания, так как модалка появляется с анимацией
        try:
            self.click(OrderPageLocators.CONFIRM_YES, timeout=20)
        except TimeoutException:
            # Резервная попытка: дождаться появления и кликнуть через JS
            el = self.wait_until_present(OrderPageLocators.CONFIRM_YES, timeout=5)
            try:
                self.execute_script("arguments[0].click();", el)
            except WebDriverException:
                # если даже JS не сработал — пробросим исключение дальше
                raise

    def is_success_modal_visible(self) -> bool:
        return self.is_visible(OrderPageLocators.SUCCESS_HEADER, timeout=20)

    # ----------------- Совместимость с тестами -----------------
    @allure.step("Шаг 1: заполнить корректные данные клиента и перейти далее")
    def fill_step_one(self):
        # Используем стабильные валидные значения, подходящие под требования формы
        self.fill_personal_info(
            first_name="Иван",
            last_name="Иванов",
            address="ул. Пушкина, д. 10",
            metro="Сокольники",
            phone="+79990000000",
        )
        self.go_next()

    @allure.step("Шаг 2: заполнить параметры аренды и отправить заказ")
    def fill_step_two(self):
        self.fill_rent_info(
            date="01.12.2030",  # валидная будущая дата; конкретное значение не проверяется тестом
            duration="сутки",
            color="black",
            comment="",
        )
        self.submit_order()