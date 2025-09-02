from selenium.webdriver.common.by import By


class BasePageLocators:
    # Общие элементы, встречающиеся на разных страницах
    COOKIE_ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")

    # Пример общей кнопки "Наверх" (если появится в приложении)
    TO_TOP_BUTTON = (By.CSS_SELECTOR, "button.to-top, .ToTop_button, [data-testid='to-top']")

    # Логотипы (часто доступны на нескольких страницах)
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class,'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")