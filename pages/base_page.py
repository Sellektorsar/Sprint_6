import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from typing import Optional, Tuple, List
from locators import BasePageLocators


Locator = Tuple[str, str]


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self._default_timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    # ---------- Helpers ----------
    def _wait(self, timeout: Optional[int] = None) -> WebDriverWait:
        return WebDriverWait(self.driver, timeout if timeout is not None else self._default_timeout)

    # ---------- Navigation ----------
    @allure.step("Открыть URL: {url}")
    def open(self, url: str):
        self.driver.get(url)

    # ---------- Find elements ----------
    @allure.step("Найти элемент: {locator}")
    def find(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        return self._wait(timeout).until(EC.presence_of_element_located(locator))

    @allure.step("Найти элементы: {locator}")
    def finds(self, locator: Locator, timeout: Optional[int] = None) -> List[WebElement]:
        try:
            self._wait(timeout).until(lambda d: len(d.find_elements(*locator)) > 0)
        except TimeoutException:
            return []
        return self.driver.find_elements(*locator)

    # ---------- Actions ----------
    @allure.step("Клик по элементу: {locator}")
    def click(self, locator: Locator, timeout: Optional[int] = None):
        el = self.wait_until_clickable(locator, timeout)
        el.click()

    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def input_text(self, locator: Locator, text: str, clear: bool = False, timeout: Optional[int] = None):
        el = self.wait_until_visible(locator, timeout)
        if clear:
            el.clear()
        el.send_keys(text)

    # ---------- Waits ----------
    @allure.step("Ждать видимость элемента: {locator}")
    def wait_until_visible(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        return self._wait(timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Ждать кликабельность элемента: {locator}")
    def wait_until_clickable(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        return self._wait(timeout).until(EC.element_to_be_clickable(locator))

    @allure.step("Ждать присутствие элемента в DOM: {locator}")
    def wait_until_present(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        return self._wait(timeout).until(EC.presence_of_element_located(locator))

    # ---------- Checks ----------
    def is_visible(self, locator: Locator, timeout: Optional[int] = None) -> bool:
        try:
            self.wait_until_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    # ---------- Utilities ----------
    @allure.step("Прокрутить до элемента: {locator}")
    def scroll_to(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        el = self.wait_until_present(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        return el

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator: Locator, timeout: Optional[int] = None) -> str:
        el = self.wait_until_visible(locator, timeout)
        return (el.text or "").strip()

    # ---------- Common actions (из общих элементов) ----------
    @allure.step("Принять куки, если баннер есть")
    def accept_cookies_if_present(self):
        try:
            if self.is_visible(BasePageLocators.COOKIE_ACCEPT_BUTTON, timeout=3):
                self.click(BasePageLocators.COOKIE_ACCEPT_BUTTON)
        except Exception:
            pass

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

    @allure.step("Нажать кнопку 'Наверх'")
    def click_to_top_button(self):
        self.click(BasePageLocators.TO_TOP_BUTTON)