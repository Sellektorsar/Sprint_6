import allure
from pages.main_page import MainPage


@allure.feature("Навигация по логотипам")
@allure.story("Клик по логотипу Самоката ведёт на главную")
def test_logo_scooter_redirects_to_main(driver, base_url):
    main = MainPage(driver)
    main.open(base_url)
    main.accept_cookies_if_present()
    main.click_order_top()

    with allure.step("Нажимаем на логотип Самоката"):
        main.click_logo_scooter()

    with allure.step("Проверяем, что мы на главной странице"):
        assert driver.current_url.rstrip('/') + '/' == base_url.rstrip('/') + '/', "Не перешли на главную страницу"


@allure.feature("Навигация по логотипам")
@allure.story("Клик по логотипу Яндекса открывает Дзен в новом окне")
def test_logo_yandex_opens_dzen_in_new_tab(driver, base_url):
    main = MainPage(driver)

    main.open(base_url)
    main.accept_cookies_if_present()

    with allure.step("Кликаем по логотипу Яндекса"):
        main.click_logo_yandex()

    with allure.step("Переключаемся в новую вкладку и проверяем URL"):
        assert len(driver.window_handles) > 1, "Не открылось новое окно"
        driver.switch_to.window(driver.window_handles[-1])
        current = driver.current_url.lower()
        assert ("dzen" in current) or ("yandex" in current), f"Ожидали Дзен/Яндекс, но открыт: {driver.current_url}"