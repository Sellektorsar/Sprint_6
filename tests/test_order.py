import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Оформление заказа")
@allure.story("Позитивный сценарий с рандомными данными через Faker и разными входами")
@pytest.mark.parametrize("entry", ["top", "bottom"])  # проверяем оба входа
def test_order_positive_flow(driver, base_url, entry, user_data, rent_data):
    main = MainPage(driver)
    order = OrderPage(driver)

    main.open(base_url)
    main.accept_cookies_if_present()

    with allure.step(f"Нажимаем кнопку 'Заказать' ({entry})"):
        if entry == "top":
            main.click_order_top()
        else:
            main.click_order_bottom()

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
        # вложим скриншот для отчёта
        allure.attach(driver.get_screenshot_as_png(), name="order_success", attachment_type=allure.attachment_type.PNG)