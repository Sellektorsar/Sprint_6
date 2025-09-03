import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from urls import DEFAULT_BASE_URL
from helpers import generate_user_data, generate_rent_data


@pytest.fixture(scope="session")
def base_url():
    raw = os.environ.get("BASE_URL", DEFAULT_BASE_URL)
    return raw.strip().rstrip("/")


@pytest.fixture(scope="session")
def driver():
    gecko_from_env = os.environ.get("GECKODRIVER")
    default_gecko = os.path.join(os.getcwd(), "geckodriver.exe")
    gecko_path = gecko_from_env if gecko_from_env else default_gecko

    options = FirefoxOptions()
    # Раскомментируйте для безголового режима
    # options.add_argument("--headless")

    if os.path.exists(gecko_path):
        service = FirefoxService(executable_path=gecko_path)
    else:
        # Если драйвер лежит в PATH
        service = FirefoxService()

    drv = webdriver.Firefox(service=service, options=options)
    drv.maximize_window()
    yield drv
    drv.quit()


@pytest.fixture()
def user_data():
    """Генерация персональных данных пользователя (ru_RU)."""
    return generate_user_data()


@pytest.fixture()
def rent_data():
    """Генерация параметров аренды: дата в ближайшие 2 недели, срок, цвет, комментарий."""
    return generate_rent_data()