import random
from faker import Faker


def generate_user_data() -> dict:
    """Генерация персональных данных пользователя (ru_RU)."""
    fake = Faker("ru_RU")
    first_name = fake.first_name()
    last_name = fake.last_name()

    # Адрес: только улица и номер дома (без города и квартиры)
    street = fake.street_name()
    house = fake.building_number()
    address = f"{street}, д. {house}"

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


def generate_rent_data() -> dict:
    """Генерация параметров аренды: дата в ближайшие 2 недели, срок, цвет, комментарий."""
    fake = Faker("ru_RU")
    date_str = fake.date_between(start_date="+1d", end_date="+14d").strftime("%d.%m.%Y")
    duration = random.choice(["сутки", "двое суток"])  # варианты срока аренды
    color = random.choice(["black", "grey"])  # доступные цвета
    comment = fake.sentence(nb_words=6)

    return {
        "date": date_str,
        "duration": duration,
        "color": color,
        "comment": comment,
    }