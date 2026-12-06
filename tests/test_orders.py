"""Автотесты ГрузоПоиска 0.0.7. Базе они не нужны: проверяется логика функций на тестовых данных."""
from datetime import timedelta

from app.routers import orders


def valid_form() -> dict:
    """Правильно заполненная форма заказа. Дата загрузки завтра, чтобы тест не устаревал."""
    load = (orders.today() + timedelta(days=1)).isoformat()
    return {
        "title": "Пиломатериалы", "description": "", "city_from": "Ульяновск",
        "city_to": "Самара", "weight": "10", "volume": "24", "body_type": "Тент",
        "price": "45000", "payment_type": "Безналичный расчёт", "load_date": load,
        "contacts": "Иванов А.А., +7 927 000-00-00", "urgency": "Обычный",
    }


def sample_orders() -> list[dict]:
    return [
        {"id": 1, "city_from": "Ульяновск", "city_to": "Самара", "body_type": "Тент", "price": 45000},
        {"id": 2, "city_from": "Казань", "city_to": "Самара", "body_type": "Реф", "price": 80000},
        {"id": 3, "city_from": "Ульяновск", "city_to": "Москва", "body_type": None, "price": 120000},
    ]


def no_filters(**changes) -> dict:
    filters = {"city_from": "", "city_to": "", "body_type": "", "max_price": ""}
    filters.update(changes)
    return filters


def ids(found: list[dict]) -> list[int]:
    return [o["id"] for o in found]


def test_valid_form_has_no_errors():
    assert orders.validate(valid_form()) == []


def test_empty_form_is_rejected():
    form = {key: "" for key in orders.FIELDS}
    errors = orders.validate(form)
    assert "Не заполнено поле «Название груза»." in errors
    assert "Не заполнено поле «Контакты»." in errors


def test_same_cities_are_rejected():
    form = valid_form()
    form["city_to"] = "ульяновск"
    assert "Город отправления и город прибытия совпадают." in orders.validate(form)


def test_weight_over_limit_is_rejected():
    form = valid_form()
    form["weight"] = "41"
    assert orders.validate(form) != []


def test_load_date_in_past_is_rejected():
    form = valid_form()
    form["load_date"] = (orders.today() - timedelta(days=1)).isoformat()
    assert "Дата загрузки не может быть в прошлом." in orders.validate(form)


def test_unknown_urgency_is_rejected():
    form = valid_form()
    form["urgency"] = "Молния"
    assert orders.validate(form) != []


def test_order_number_must_be_positive_integer():
    assert orders.parse_order_id("15") == 15
    assert orders.parse_order_id("0") is None
    assert orders.parse_order_id("abc") is None
    assert orders.parse_order_id("99999999999") is None


def test_filter_without_conditions_keeps_everything():
    assert ids(orders.filter_orders(sample_orders(), no_filters())) == [1, 2, 3]


def test_filter_by_city_ignores_case_and_part_of_name():
    found = orders.filter_orders(sample_orders(), no_filters(city_from="улья"))
    assert ids(found) == [1, 3]


def test_filter_by_both_cities():
    found = orders.filter_orders(sample_orders(), no_filters(city_from="Ульяновск", city_to="Самара"))
    assert ids(found) == [1]


def test_filter_by_body_type_and_price():
    assert ids(orders.filter_orders(sample_orders(), no_filters(body_type="Реф"))) == [2]
    assert ids(orders.filter_orders(sample_orders(), no_filters(max_price="80000"))) == [1, 2]


def test_wrong_filter_values_are_reported_and_not_applied():
    filters = no_filters(body_type="Самолёт", max_price="много")
    assert len(orders.check_filters(filters)) == 2
    assert ids(orders.filter_orders(sample_orders(), filters)) == [1, 2, 3]
