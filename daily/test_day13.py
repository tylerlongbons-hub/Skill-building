import pytest
import sqlite3
from day13_transactions import (
    init_db,
    add_account,
    get_balance,
    delete_account,
    transfer,
)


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
            "SELECT name FROM sqlite_master WHERE type='table' AND name = 'accounts'"
        ).fetchone()
    assert row == ("accounts",)


def test_init_db_safe_twice(db):
    init_db(db)
    with sqlite3.connect(db) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name = 'accounts'"
        ).fetchone()
    assert row == ("accounts",)


def test_add_account(db):
    assert add_account(db, "Tyler", 300.0) == 1


def test_add_multiple_accounts(db):
    assert add_account(db, "Tyler", 300.0) == 1
    assert add_account(db, "Kassie", 500.0) == 2


def test_add_account_no_balance(db):
    assert add_account(db, "Tyler", 0.0) == 1


def test_add_account_no_owner(db):
    with pytest.raises(ValueError):
        add_account(db, "", 50.0)


def test_add_account_negative_balance(db):
    with pytest.raises(ValueError):
        add_account(db, "Tyler", -50.0)


def test_get_balance(db):
    user_id = add_account(db, "Tyler", 300.0)
    assert get_balance(db, user_id) == 300.0


def test_get_balance_no_account(db):
    assert get_balance(db, 1) == None


def test_delete_account(db):
    user_id = add_account(db, "Tyler", 300.0)
    assert delete_account(db, user_id) == True


def test_delete_account_doesnt_exist(db):
    assert delete_account(db, 1) == False


def test_transfer(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    transfer(db, first_id, sec_id, 100.0)
    assert get_balance(db, first_id) == 200.0
    assert get_balance(db, sec_id) == 600.0


def test_transfer_negative_amount(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    with pytest.raises(ValueError):
        transfer(db, first_id, sec_id, -100.0)


def test_transfer_zero(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    with pytest.raises(ValueError):
        transfer(db, first_id, sec_id, 0.0)


def test_transfer_to_account_doesnt_exist(db):
    first_id = add_account(db, "Tyler", 300.0)
    with pytest.raises(ValueError):
        transfer(db, first_id, 2, 100.0)
    assert get_balance(db, first_id) == 300.0


def test_transfer_from_id_insufficient_balance(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    with pytest.raises(ValueError):
        transfer(db, first_id, sec_id, 400.0)
    assert get_balance(db, first_id) == 300.0
    assert get_balance(db, sec_id) == 500.0


def test_transfer_from_id_exact_balance(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    transfer(db, first_id, sec_id, 300.0)
    assert get_balance(db, first_id) == 0.0
    assert get_balance(db, sec_id) == 800.0


def test_transfer_failed_balances_unchanged(db):
    first_id = add_account(db, "Tyler", 300.0)
    sec_id = add_account(db, "Kassie", 500.0)
    with pytest.raises(ValueError):
        transfer(db, first_id, sec_id, 400.0)
    assert get_balance(db, first_id) == 300.0
    assert get_balance(db, sec_id) == 500.0


def test_transfer_from_doesnt_exist(db):
    first_id = add_account(db, "Tyler", 300.0)
    with pytest.raises(ValueError):
        transfer(db, 2, first_id, 100)
    assert get_balance(db, first_id) == 300.0
