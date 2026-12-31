from sqlalchemy import Engine, select
from sqlalchemy.orm import Session
from .models import Category, Item


def add_category(engine: Engine, name: str) -> int:
    """Inserts a new category, commits and returns the category id. Raises ValueError if name is blank"""
    if name.strip() == "":
        raise ValueError(f"Category name cannot be blank: {name!r}")

    with Session(engine) as session:
        category = Category(name=name)
        session.add(category)
        session.commit()
        return category.id


def add_item(
    engine: Engine, category_id: int, name: str, quantity: int, price: float
) -> int:
    """Insert item, commit and return item id. Raise ValueError if the category doesnt exist, quantity < 0, price < 0 or name is ''"""
    if name.strip() == "":
        raise ValueError(f"Category name cannot be blank: {name!r}")

    if quantity < 0:
        raise ValueError(
            f"Quantity has to be greater than or eqaul to 0. Got: {quantity}"
        )

    if price < 0:
        raise ValueError(f"Price has to be greater than or eqaul to 0. Got: {price}")

    with Session(engine) as session:
        if session.get(Category, category_id) is None:
            raise ValueError(f"Unknown category: {category_id}")
        item = Item(category_id=category_id, name=name, quantity=quantity, price=price)
        session.add(item)
        session.commit()
        return item.id


def update_quantity(engine: Engine, item_id: int, new_quantity: int) -> bool:
    """
    Updates item.quantity, commits and returns True.
    Raise ValueError if new_quantity < 0
    Return False if item doesn't exist
    """
    if new_quantity < 0:
        raise ValueError(f"New quantity cannot be negative: {new_quantity}")
    with Session(engine) as session:
        item = session.get(Item, item_id)
        if item is None:
            return False

        item.quantity = new_quantity
        session.commit()
        return True


def delete_category(engine: Engine, category_id: int) -> bool:
    """
    Delete category, commit and return true
    Return False if category doesn't exist
    """
    with Session(engine) as session:
        category = session.get(Category, category_id)
        if category is None:
            return False
        session.delete(category)
        session.commit()
        return True


def catergory_summary(engine: Engine) -> list[dict]:
    """
    Return list of sorted dicts based on category.name ascending
    it should look like this
    [{"id": cat.id, "name": cat.name, "item_count": len(cat.items), "total_value": round(sum(i.quantity * i.price for i in cat.items), 2)}]
    """
    categories = []
    with Session(engine) as session:
        stmt = select(Category).order_by(Category.name)
        categories = session.scalars(stmt).all()
        return [
            {
                "id": cat.id,
                "name": cat.name,
                "item_count": len(cat.items),
                "total_value": round(sum(i.quantity * i.price for i in cat.items), 2),
            }
            for cat in categories
        ]
