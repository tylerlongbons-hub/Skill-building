import sqlite3

from pathlib import Path


def init_db(db_path: Path) -> None:
    """Create accounts table if it doesn't already exist. Must be safe to call twice"""

    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS accounts(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                owner TEXT NOT NULL,
                balance REAL NOT NULL
            )
            """)


def add_account(db_path: Path, owner: str, balance: float) -> int:
    """Inserts the account and returns the new id.
    Raise ValueError if owner is blank or if balance is less than 0"""

    if owner.strip() == "":
        raise ValueError(f"Invalid owner: {owner!r}")
    if balance < 0:
        raise ValueError(f"Invalid balance: {balance}")
    with sqlite3.connect(db_path) as conn:
        return conn.execute(
            "INSERT INTO accounts (owner, balance) VALUES (?, ?)",
            (owner, balance),
        ).lastrowid


def get_balance(db_path: Path, account_id: int) -> float | None:
    """Returns the accounts balance. Returns None if the account does not exist"""

    with sqlite3.connect(db_path) as conn:
        balance = conn.execute(
            """
        SELECT
            balance
        FROM accounts
        WHERE id = ?
        """,
            (account_id,),
        ).fetchone()

        if balance is None:
            return None
        return balance[0]


def delete_account(db_path: Path, account_id: int) -> bool:
    """Deletes the account and return true if it was deleted, false if no account had the id"""

    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("DELETE FROM accounts WHERE id = ?", (account_id,))
        return cursor.rowcount > 0


def transfer(db_path: Path, from_id: int, to_id: int, amount: float) -> None:
    """
    Raise ValueError if amount <= 0
    Raise ValueError if either account does not exist
    Raise ValueError if from_id has a balance lower than amount.
    Subtract amount from from_id and add amount to to_id
    If a transaction fails both accounts must not change
    """
    if amount <= 0:
        raise ValueError(f"Invalid amount: {amount}")

    with sqlite3.connect(db_path) as conn:
        # Check to see if from_id exists and has enough balance for the transfer
        row = conn.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (from_id,),
        ).fetchone()
        if row is None:
            raise ValueError(f"Unknown account: {from_id}")
        if row[0] < amount:
            raise ValueError("Not enough in account to transfer!")

        # Subtract the amount from the from_id balance
        conn.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_id),
        )

        # Add the amount to the to_id balance
        cursor = conn.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id),
        )

        if cursor.rowcount == 0:
            raise ValueError(f"Unknown account: {to_id}")
