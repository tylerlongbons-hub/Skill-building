import sqlite3
from pathlib import Path


def init_db(db_path: Path) -> None:
    """Initialize customers and orders tables. Enable foreign keys"""

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
            """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS orders(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL REFERENCES customers(id),
                item TEXT NOT NULL,
                amount REAL NOT NULL
                )
            """)


def add_customer(db_path: Path, name: str) -> int:
    """Add a customer to the customer table, raise ValueError on blank name"""

    if name.strip() == "":
        raise ValueError(f"Invalid name: {name!r}")
    with sqlite3.connect(db_path) as conn:
        return conn.execute(
            "INSERT INTO customers (name) VALUES (?)",
            (name,),
        ).lastrowid


def add_order(db_path: Path, customer_id: int, item: str, amount: float) -> int:
    """Add an order to the orders table.
    raise ValueError on negative amount or blank item name
    raise ValueError on a sqlite integrity error on the foreign key
    """

    if item.strip() == "":
        raise ValueError(f"Invalid item: {item!r}")
    if amount < 0:
        raise ValueError(f"Invalid amount: {amount!r}")
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            cursor = conn.execute(
                "INSERT INTO orders (customer_id, item, amount) VALUES (?, ?, ?)",
                (customer_id, item, amount),
            )
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Unknown customer: {customer_id}") from exc
    return cursor.lastrowid


def customer_totals(db_path: Path) -> list[dict]:
    """Return list of dicts that contains customer name, order count and total spent
    {"customer": "Alex", "order_count": 2, "total_spent": 45.5}
    """
    results = []
    with sqlite3.connect(db_path) as conn:
        rows = conn.execute("""
            SELECT
                c.name,
                COUNT(o.id) AS order_count,
                COALESCE(SUM(o.amount), 0) AS orders_total
            FROM customers c LEFT JOIN orders o ON c.id = o.customer_id
            GROUP BY c.id
            ORDER BY orders_total DESC, c.name ASC
        """).fetchall()

        for name, order_count, orders_total in rows:
            results.append(
                {
                    "customer": name,
                    "order_count": order_count,
                    "total_spent": round(orders_total, 2),
                }
            )

    return results
