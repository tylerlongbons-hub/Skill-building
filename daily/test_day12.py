import pytest
import sqlite3
from day12_joins import init_db, add_customer, add_order, customer_totals


@pytest.fixture
def db(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    return path


def test_init_db_creates_table(tmp_path):
    path = tmp_path / "test.db"
    init_db(path)
    with sqlite3.connect(path) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('customers', 'orders') ORDER BY name"
        ).fetchall()
    assert row == [("customers",), ("orders",)]


def test_init_db_safe_twice(db):
    init_db(db)
    with sqlite3.connect(db) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('customers', 'orders') ORDER BY name"
        ).fetchall()
    assert row == [("customers",), ("orders",)]


def test_add_customer(db):
    first_id = add_customer(db, "Tyler")
    sec_id = add_customer(db, "Kassie")
    assert first_id == 1
    assert sec_id == 2


def test_add_customer_blank_name(db):
    with pytest.raises(ValueError):
        add_customer(
            db,
            " ",
        )


def test_add_order(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    first_id = add_order(db, 1, "PC", 1200.0)
    sec_id = add_order(db, 2, "Plant", 8.5)
    assert first_id == 1
    assert sec_id == 2


def test_add_order_zero_amount(db):
    add_customer(db, "Tyler")
    assert add_order(db, 1, "Nothing", 0.0) == 1


def test_add_order_no_item(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    with pytest.raises(ValueError):
        add_order(
            db,
            1,
            " ",
            5.0,
        )


def test_add_order_negative_amount(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    with pytest.raises(ValueError):
        add_order(
            db,
            1,
            "Negative",
            -5.0,
        )


def test_unknown_customer_add_order(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    with pytest.raises(ValueError):
        add_order(db, 3, "Owala", 20.0)


def test_customer_totals(db):
    add_customer(db, "Tyler")
    add_order(db, 1, "PC", 1200.0)
    assert customer_totals(db) == [
        {"customer": "Tyler", "order_count": 1, "total_spent": 1200.00}
    ]


def test_customer_totals_multiple(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    add_order(db, 1, "PC", 1200.0)
    add_order(db, 2, "Plant", 8.0)
    add_order(db, 1, "Owala", 40.0)
    add_order(db, 2, "Nails", 20.0)
    add_order(db, 1, "Gas", 60.0)
    assert customer_totals(db) == [
        {"customer": "Tyler", "order_count": 3, "total_spent": 1300.00},
        {"customer": "Kassie", "order_count": 2, "total_spent": 28.00},
    ]


def test_customer_totals_empty(db):
    assert customer_totals(db) == []


def test_customers_totals_no_orders(db):
    add_customer(db, "Tyler")
    assert customer_totals(db) == [
        {"customer": "Tyler", "order_count": 0, "total_spent": 0.00}
    ]


def test_customer_totals_order_by_name(db):
    add_customer(db, "Tyler")
    add_customer(db, "Kassie")
    add_order(db, 1, "Plant", 8.0)
    add_order(db, 2, "Plant", 8.0)
    assert customer_totals(db) == [
        {"customer": "Kassie", "order_count": 1, "total_spent": 8.00},
        {"customer": "Tyler", "order_count": 1, "total_spent": 8.00},
    ]
