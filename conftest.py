import os
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import random
from faker import Faker


DEFAULT_BASE_URL = "https://qa-scooter.praktikum-services.ru/"


@pytest.fixture(scope="session")
def base_url():
    return os.environ.get("BASE_URL", DEFAULT_BASE_URL)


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
    fake = Faker("ru_RU")
    first_name = fake.first_name()
    last_name = fake.last_name()
    # Адрес: только улица и номер дома (без города и квартиры)
    street = fake.street_name()
    house = fake.building_number()
    address = f"ул. {street}, д. {house}"
    # Выбираем валидную станцию метро из списка, который точно есть в выпадающем списке
    valid_metro = [
        "Сокольники",
        "ВДНХ",
        "Тверская",
        "Кузнецкий мост",
        "Преображенская площадь",
        "Чистые пруды",
        "Парк культуры",
    ]
    metro = random.choice(valid_metro)
    # Генерируем мобильный номер в формате +7XXXXXXXXXX (11 цифр после +)
    phone = "+79" + "".join(str(random.randint(0, 9)) for _ in range(9))
    return {
        "first_name": first_name,
        "last_name": last_name,
        "address": address,
        "metro": metro,
        "phone": phone,
    }


@pytest.fixture()
def rent_data():
    """Генерация параметров аренды: дата в ближайшие 2 недели, срок, цвет, комментарий."""
    fake = Faker("ru_RU")
    date_str = fake.date_between(start_date="+1d", end_date="+14d").strftime("%d.%m.%Y")
    duration = random.choice(["сутки", "двое суток"])  
    color = random.choice(["black", "grey"])  
    comment = fake.sentence(nb_words=6)
    return {
        "date": date_str,
        "duration": duration,
        "color": color,
        "comment": comment,
    }