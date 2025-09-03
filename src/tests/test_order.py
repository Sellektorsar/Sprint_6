import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Оформление заказа")
class TestOrder:
    @allure.title("Оформление заказа: через верхнюю кнопку 'Заказать'")
    def test_order_via_top_button(self, driver, base_url):
        main = MainPage(driver)
        main.open(base_url)
        main.accept_cookies_if_present()
        main.click_order_top()

        order = OrderPage(driver)
        order.fill_step_one()
        order.fill_step_two()
        with allure.step("Подтверждаем оформление"):
            order.confirm_order()
        with allure.step("Проверяем успешное оформление заказа"):
            assert order.is_success_modal_visible()

    @allure.title("Оформление заказа: через нижнюю кнопку 'Заказать'")
    def test_order_via_bottom_button(self, driver, base_url):
        main = MainPage(driver)
        main.open(base_url)
        main.accept_cookies_if_present()
        main.click_order_bottom()

        order = OrderPage(driver)
        order.fill_step_one()
        order.fill_step_two()
        with allure.step("Подтверждаем оформление"):
            order.confirm_order()
        with allure.step("Проверяем успешное оформление заказа"):
            assert order.is_success_modal_visible()

    @allure.story("Позитивный сценарий с рандомными данными через Faker и разными входами")
    @allure.title("Позитивный флоу: оформление заказа (вариант входа: {entry})")
    @pytest.mark.parametrize("entry", ["top", "bottom"])  # проверяем оба варианта входа
    def test_order_positive_flow(self, driver, base_url, entry, user_data, rent_data):
        main = MainPage(driver)
        order = OrderPage(driver)

        main.open(base_url)
        main.accept_cookies_if_present()

        with allure.step(f"Нажимаем кнопку 'Заказать' ({entry})"):
            # Вызываем метод по имени без условных операторов в тесте
            getattr(main, f"click_order_{entry}")()

        with allure.step("Заполняем данные клиента"):
            order.fill_personal_info(
                user_data["first_name"], user_data["last_name"], user_data["address"], user_data["metro"], user_data["phone"],
            )
            order.go_next()

        with allure.step("Заполняем параметры аренды и подтверждаем заказ"):
            order.fill_rent_info(rent_data["date"], rent_data["duration"], rent_data["color"], rent_data.get("comment", ""))
            order.submit_order()
            order.confirm_order()

        with allure.step("Проверяем модальное окно об успешном оформлении"):
            assert order.is_success_modal_visible(), "Не появилось окно об успешном создании заказа"
            # вложим скриншот для отчёта без прямого обращения к driver
            allure.attach(order.get_screenshot_png(), name="order_success", attachment_type=allure.attachment_type.PNG)