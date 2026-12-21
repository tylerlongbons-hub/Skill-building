import pytest
import sqlite3
from day11_sqlite import init_db, add_movie, list_movies, mark_watched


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
            "SELECT name FROM sqlite_master WHERE type='table' AND name='movies'"
        ).fetchone()
    assert row == ("movies",)


def test_init_db_safe_twice(db):
    init_db(db)
    with sqlite3.connect(db) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='movies'"
        ).fetchone()
    assert row == ("movies",)


def test_add_movie(db):
    first_id = add_movie(db, "The Avengers", 2012, True)
    sec_id = add_movie(db, "The Avengers: Age of Ultron", 2015, True)
    assert first_id == 1
    assert sec_id == 2


def test_add_movie_blank_title(db):
    with pytest.raises(ValueError):
        add_movie(db, " ", 2016)


def test_add_move_valid_year(db):
    assert add_movie(db, "Old", 1888) == 1


def test_add_move_bad_year(db):
    with pytest.raises(ValueError):
        add_movie(db, "Old", 1887)


def test_list_movies(db):
    first_id = add_movie(db, "The Avengers", 2012, True)
    sec_id = add_movie(db, "The Avengers: Age of Ultron", 2015, True)
    assert list_movies(db) == [
        {"id": 1, "title": "The Avengers", "year": 2012, "watched": True},
        {
            "id": 2,
            "title": "The Avengers: Age of Ultron",
            "year": 2015,
            "watched": True,
        },
    ]


def test_list_movies_order(db):
    first_id = add_movie(db, "The Avengers: Age of Ultron", 2015, True)
    sec_id = add_movie(db, "The Avengers", 2012, True)
    assert list_movies(db) == [
        {"id": 2, "title": "The Avengers", "year": 2012, "watched": True},
        {
            "id": 1,
            "title": "The Avengers: Age of Ultron",
            "year": 2015,
            "watched": True,
        },
    ]


def test_list_movies_empty(db):
    assert list_movies(db) == []


def test_list_movies_only_true(db):
    first_id = add_movie(db, "The Avengers", 2012, True)
    sec_id = add_movie(db, "The Avengers: Age of Ultron", 2015, False)
    assert list_movies(db, True) == [
        {"id": 1, "title": "The Avengers", "year": 2012, "watched": True},
    ]


def test_update_movie_watched(db):
    first_id = add_movie(db, "The Avengers", 2012, False)
    assert mark_watched(db, 1) == True
    movies = list_movies(db)
    assert movies[0]["watched"] is True


def test_update_movie_watched_no_movie(db):
    assert mark_watched(db, 1) == False
