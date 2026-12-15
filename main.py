from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
from address_normalizer import parse


def parse_address(address):
    result = parse(address)

    print("Город:", result.city.value)
    print("Улица:", result.street.value)
    print("Дом:", result.house_num.value)
    print("Квартира:", result.apartment.value)


if __name__ == '__main__':
    calculate_salary()
    get_employees()
else:
    print(datetime.now())