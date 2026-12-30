import pytest
from sqlalchemy import inspect, select
from sqlalchemy.orm import Session
from day15_relationships import (
    Card,
    create_db,
    add_deck,
    add_card,
    get_deck_cards,
    delete_deck,
)


@pytest.fixture
def engine(tmp_path):
    eng = create_db(tmp_path / "test.db")
    yield eng
    eng.dispose()


def test_create_db_creates_table(tmp_path):
    eng = create_db(tmp_path / "test.db")
    try:
        assert "decks" in inspect(eng).get_table_names()
        assert "cards" in inspect(eng).get_table_names()
    finally:
        eng.dispose()


def test_create_db_safe_twice(tmp_path):
    path = tmp_path / "test.db"
    eng1 = create_db(path)
    eng2 = create_db(path)
    try:
        assert "decks" in inspect(eng2).get_table_names()
        assert "cards" in inspect(eng2).get_table_names()
    finally:
        eng1.dispose()
        eng2.dispose()


def test_add_deck(engine):
    deck_id = add_deck(engine, "Deck1")
    assert deck_id == 1


def test_add_deck_no_name(engine):
    with pytest.raises(ValueError):
        add_deck(engine, "")


def test_add_card(engine):
    deck_id = add_deck(engine, "Spanish")
    card_id = add_card(engine, deck_id, "Hello", "Hola")
    assert card_id == 1


def test_add_card_no_front(engine):
    deck_id = add_deck(engine, "Spanish")
    with pytest.raises(ValueError):
        add_card(engine, deck_id, "", "Hola")


def test_add_card_no_back(engine):
    deck_id = add_deck(engine, "Spanish")
    with pytest.raises(ValueError):
        add_card(engine, deck_id, "Hello", "")


def test_add_multiple_cards(engine):
    deck_id = add_deck(engine, "Spanish")
    card_id1 = add_card(engine, deck_id, "Hello", "Hola")
    card_id2 = add_card(engine, deck_id, "Food", "Comida")
    assert card_id1 == 1
    assert card_id2 == 2


def test_add_card_unknown_deck(engine):
    with pytest.raises(ValueError):
        add_card(engine, 1, "Hello", "Hola")


def test_get_deck_cards(engine):
    deck_id = add_deck(engine, "Spanish")
    card_id1 = add_card(engine, deck_id, "Hello", "Hola")
    card_id2 = add_card(engine, deck_id, "Food", "Comida")
    assert get_deck_cards(engine, deck_id) == [
        {"id": 1, "front": "Hello", "back": "Hola"},
        {"id": 2, "front": "Food", "back": "Comida"},
    ]


def test_get_deck_cards_empty_deck(engine):
    deck_id = add_deck(engine, "Spanish")
    assert get_deck_cards(engine, deck_id) == []


def test_get_deck_cards_no_deck_id(engine):
    assert get_deck_cards(engine, 1) is None


def test_delete_deck(engine):
    deck_id = add_deck(engine, "Spanish")
    add_card(engine, deck_id, "Hello", "Hola")
    add_card(engine, deck_id, "Food", "Comida")
    assert delete_deck(engine, deck_id) is True
    assert get_deck_cards(engine, deck_id) is None
    with Session(engine) as session:
        remaining_cards = session.scalars(select(Card)).all()
    assert remaining_cards == []


def test_delete_deck_doesnt_exist(engine):
    assert delete_deck(engine, 1) is False


def test_multi_deck(engine):
    spanish_deck = add_deck(engine, "Spanish")
    english_deck = add_deck(engine, "English")
    add_card(engine, spanish_deck, "Hello", "Hola")
    add_card(engine, spanish_deck, "Food", "Comida")
    add_card(engine, english_deck, "Hola", "Hello")
    add_card(engine, english_deck, "Comida", "Food")
    assert get_deck_cards(engine, english_deck) == [
        {"id": 3, "front": "Hola", "back": "Hello"},
        {"id": 4, "front": "Comida", "back": "Food"},
    ]
