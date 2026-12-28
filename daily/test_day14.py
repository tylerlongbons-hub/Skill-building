import pytest
from sqlalchemy import inspect
from day14_sqlalchemy import create_db, add_task, list_tasks, complete_task, delete_task


@pytest.fixture
def engine(tmp_path):
    eng = create_db(tmp_path / "test.db")
    yield eng
    eng.dispose()


def test_create_db_creates_table(tmp_path):
    eng = create_db(tmp_path / "test.db")
    try:
        assert "tasks" in inspect(eng).get_table_names()
    finally:
        eng.dispose()


def test_create_db_safe_twice(tmp_path):
    path = tmp_path / "test.db"
    eng1 = create_db(path)
    eng2 = create_db(path)
    try:
        assert "tasks" in inspect(eng2).get_table_names()
    finally:
        eng1.dispose()
        eng2.dispose()


def test_add_task(engine):
    task_id = add_task(engine, "Daily Coding")
    assert task_id == 1
    assert list_tasks(engine) == [{"id": 1, "title": "Daily Coding", "done": False}]


def test_add_task_no_title(engine):
    with pytest.raises(ValueError):
        add_task(engine, " ")


def test_list_multiple_tasks(engine):
    add_task(engine, "Daily Coding")
    add_task(engine, "Daily Spanish")
    assert list_tasks(engine) == [
        {"id": 1, "title": "Daily Coding", "done": False},
        {"id": 2, "title": "Daily Spanish", "done": False},
    ]


def test_list_tasks_include_done_is_false(engine):
    add_task(engine, "Daily Coding")
    add_task(engine, "Daily Spanish")
    complete_task(engine, 2)
    assert list_tasks(engine, False) == [
        {"id": 1, "title": "Daily Coding", "done": False}
    ]


def test_list_tasks_empty(engine):
    assert list_tasks(engine) == []


def test_list_complete_task(engine):
    add_task(engine, "Daily Coding")
    assert complete_task(engine, 1) is True
    assert list_tasks(engine) == [{"id": 1, "title": "Daily Coding", "done": True}]


def test_list_complete_task_doesnt_exist(engine):
    add_task(engine, "Daily Coding")
    assert complete_task(engine, 2) is False
    assert list_tasks(engine) == [{"id": 1, "title": "Daily Coding", "done": False}]


def test_list_delete_task(engine):
    add_task(engine, "Daily Coding")
    assert delete_task(engine, 1) is True
    assert list_tasks(engine) == []


def test_list_delete_task_doesnt_exist(engine):
    add_task(engine, "Daily Coding")
    assert delete_task(engine, 2) is False
    assert list_tasks(engine) == [{"id": 1, "title": "Daily Coding", "done": False}]
