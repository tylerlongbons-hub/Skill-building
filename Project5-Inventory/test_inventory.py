import pytest
from sqlalchemy import inspect, select
from sqlalchemy.orm import Session
from inventory.models import Item
from inventory.db import create_db
from inventory.service import (
    add_category,
    add_item,
    update_quantity,
    delete_category,
    category_summary,
)
from inventory.report import format_report


@pytest.fixture
def engine(tmp_path):
    eng = create_db(tmp_path / "test.db")
    yield eng
    eng.dispose()


def test_create_db_creates_table(tmp_path):
    eng = create_db(tmp_path / "test.db")
    try:
        assert "categories" in inspect(eng).get_table_names()
        assert "items" in inspect(eng).get_table_names()
    finally:
        eng.dispose()


def test_create_db_safe_twice(tmp_path):
    path = tmp_path / "test.db"
    eng1 = create_db(path)
    eng2 = create_db(path)
    try:
        assert "categories" in inspect(eng2).get_table_names()
        assert "items" in inspect(eng2).get_table_names()
    finally:
        eng1.dispose()
        eng2.dispose()


def test_add_category(engine):
    category_id = add_category(engine, "Camping Gear")
    assert category_id == 1


def test_add_category_no_name(engine):
    with pytest.raises(ValueError):
        add_category(engine, "")


def test_add_item(engine):
    category_id = add_category(engine, "Camping Gear")
    item_id = add_item(engine, category_id, "Tent", 10, 35.0)
    assert item_id == 1


def test_add_item_no_name(engine):
    category_id = add_category(engine, "Camping Gear")
    with pytest.raises(ValueError):
        add_item(engine, category_id, "", 10, 35.0)


def test_add_item_no_category(engine):
    add_category(engine, "Camping Gear")
    with pytest.raises(ValueError):
        add_item(engine, 99, "Tent", 10, 35.0)


def test_add_item_negative_quantity(engine):
    category_id = add_category(engine, "Camping Gear")
    with pytest.raises(ValueError):
        add_item(engine, category_id, "Tent", -10, 35.0)


def test_add_item_negative_price(engine):
    category_id = add_category(engine, "Camping Gear")
    with pytest.raises(ValueError):
        add_item(engine, category_id, "Tent", 10, -35.0)


def test_add_item_zero_quantity(engine):
    category_id = add_category(engine, "Camping Gear")
    item_id = add_item(engine, category_id, "Tent", 0, 35.0)
    assert item_id == 1


def test_add_item_zero_price(engine):
    category_id = add_category(engine, "Camping Gear")
    item_id = add_item(engine, category_id, "Tent", 10, 0.0)
    assert item_id == 1


def test_add_multiple_items(engine):
    category_id = add_category(engine, "Camping Gear")
    item1 = add_item(engine, category_id, "Tent", 10, 35.0)
    item2 = add_item(engine, category_id, "Chair", 15, 15.0)
    assert item1 == 1
    assert item2 == 2


def test_update_quantity(engine):
    category_id = add_category(engine, "Camping Gear")
    item_id = add_item(engine, category_id, "Tent", 10, 35.0)
    assert update_quantity(engine, item_id, 5) is True
    assert category_summary(engine) == [
        {"id": 1, "name": "Camping Gear", "item_count": 1, "total_value": 175.0}
    ]


def test_update_quantity_negative(engine):
    category_id = add_category(engine, "Camping Gear")
    item_id = add_item(engine, category_id, "Tent", 10, 35.0)
    with pytest.raises(ValueError):
        update_quantity(engine, item_id, -5)


def test_update_quantity_zero_allowed(engine):
    add_category(engine, "Camping Gear")
    item_id = add_item(engine, 1, "Tent", 10, 35.0)
    assert update_quantity(engine, item_id, 0) is True


def test_update_quantity_item_doesnt_exist(engine):
    add_category(engine, "Camping Gear")
    assert update_quantity(engine, 1, 5) is False


def test_delete_only_category(engine):
    cat_id = add_category(engine, "Camping Gear")
    add_item(engine, 1, "Tent", 10, 35.0)
    add_item(engine, 1, "Chair", 15, 15.0)
    assert delete_category(engine, cat_id) is True
    with Session(engine) as session:
        remaining_items = session.scalars(select(Item)).all()
    assert remaining_items == []


def test_delete_single_category(engine):
    cat_id = add_category(engine, "Camping Gear")
    cat_id2 = add_category(engine, "Soccer")
    add_item(engine, cat_id, "Tent", 10, 35.0)
    add_item(engine, cat_id, "Chair", 15, 15.0)
    add_item(engine, cat_id2, "Cleats", 2, 50.0)
    assert delete_category(engine, cat_id) is True
    with Session(engine) as session:
        remaining = session.scalars(select(Item)).all()
        remaining_items = [item.name for item in remaining]
    assert remaining_items == ["Cleats"]


def test_delete_category_doesnt_exist(engine):
    assert delete_category(engine, 1) is False


def test_category_summary(engine):
    add_category(engine, "Camping Gear")
    add_category(engine, "Art")
    add_category(engine, "Soccer")
    add_item(engine, 1, "Tent", 10, 35.0)
    add_item(engine, 1, "Chair", 15, 15.0)
    add_item(engine, 2, "Paint", 10, 3.0)
    assert category_summary(engine) == [
        {"id": 2, "name": "Art", "item_count": 1, "total_value": 30.0},
        {"id": 1, "name": "Camping Gear", "item_count": 2, "total_value": 575.0},
        {"id": 3, "name": "Soccer", "item_count": 0, "total_value": 0.0},
    ]


def test_category_summary_empty(engine):
    assert category_summary(engine) == []


def test_category_summary_rounding(engine):
    add_category(engine, "Camping Gear")
    add_item(engine, 1, "Tent", 3, 0.111)
    assert category_summary(engine) == [
        {"id": 1, "name": "Camping Gear", "item_count": 1, "total_value": 0.33}
    ]


def test_category_report_no_categories(engine):
    assert format_report(engine) == "No categories found."


def test_category_report(engine):
    add_category(engine, "Camping Gear")
    add_category(engine, "Art")
    add_item(engine, 1, "Tent", 10, 35.0)
    add_item(engine, 1, "Chair", 15, 15.0)
    add_item(engine, 2, "Paint", 10, 3.0)
    assert (
        format_report(engine)
        == "Art: 1 items ($30.00)\nCamping Gear: 2 items ($575.00)"
    )
