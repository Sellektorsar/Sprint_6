import allure
from pages.main_page import MainPage


@allure.feature("Навигация")
class TestNavigation:
    @allure.title("Клик по логотипу Самоката ведет на главную")
    def test_scooter_logo_navigates_home(self, driver, base_url):
        main = MainPage(driver)
        main.open(base_url + "/order")
        main.accept_cookies_if_present()
        main.click_logo_scooter()
        with allure.step("Проверяем, что мы на главной странице"):
            assert main.get_current_url().rstrip("/").strip() == base_url.rstrip("/").strip()

    @allure.title("Клик по логотипу Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_opens_dzen(self, driver, base_url):
        main = MainPage(driver)
        main.open(base_url)
        main.click_logo_yandex()
        main.switch_to_last_tab()
        with allure.step("Проверяем, что открыт Дзен"):
            assert "dzen.ru" in main.get_current_url()