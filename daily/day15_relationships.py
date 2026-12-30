from pathlib import Path
from sqlalchemy import Engine, ForeignKey, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models"""


class Deck(Base):
    """A deck who can have many cards"""

    __tablename__ = "decks"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    cards: Mapped[list["Card"]] = relationship(
        back_populates="deck", cascade="all, delete-orphan"
    )


class Card(Base):
    """A card belonging to a deck"""

    __tablename__ = "cards"
    id: Mapped[int] = mapped_column(primary_key=True)
    front: Mapped[str] = mapped_column(nullable=False)
    back: Mapped[str] = mapped_column(nullable=False)
    deck_id: Mapped[int] = mapped_column(ForeignKey("decks.id"), nullable=False)
    deck: Mapped["Deck"] = relationship(back_populates="cards")


def create_db(db_path: Path) -> Engine:
    """Create a SQLite engine and is safe to call twice"""

    engine = create_engine(f"sqlite:///{db_path}")
    Base.metadata.create_all(engine)
    return engine


def add_deck(engine: Engine, name: str) -> int:
    """Inserts a new deck, commits and returns deck.id. throws ValueError if name is ''"""

    if name.strip() == "":
        raise ValueError(f"Deck name cannot be blank: {name!r}")

    with Session(engine) as session:
        deck = Deck(name=name)
        session.add(deck)
        session.commit()
        return deck.id


def add_card(engine: Engine, deck_id: int, front: str, back: str) -> int:
    """Insert a new card, commit and return card.id, throw ValueError if front or back are '' or if Deck does not exist"""

    if front.strip() == "" or back.strip() == "":
        raise ValueError(
            f"Front and back cannot be blank. front: {front!r} back: {back!r}"
        )

    with Session(engine) as session:
        if session.get(Deck, deck_id) is None:
            raise ValueError(f"Unknown deck: {deck_id}")
        card = Card(deck_id=deck_id, front=front, back=back)
        session.add(card)
        session.commit()
        return card.id


def get_deck_cards(engine: Engine, deck_id: int) -> list[dict] | None:
    """Looks up Deck and return that decks cards ordered by id ascending as a list of dicts. returns none if the deck doesnt exist"""

    with Session(engine) as session:
        deck = session.get(Deck, deck_id)
        if deck is None:
            return None
        return [
            {"id": c.id, "front": c.front, "back": c.back}
            for c in sorted(deck.cards, key=lambda c: c.id)
        ]


def delete_deck(engine: Engine, deck_id: int) -> bool:
    """Look up deck by deck id and delete it, return False if it doesnt exist or True if it was deleted"""

    with Session(engine) as session:
        deck = session.get(Deck, deck_id)
        if deck is None:
            return False
        session.delete(deck)
        session.commit
        return True
