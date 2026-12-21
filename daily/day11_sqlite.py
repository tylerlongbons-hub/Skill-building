import sqlite3
from pathlib import Path


def init_db(db_path: Path) -> None:
    """Initialize datebase if it has not been initialized already"""

    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                year INTEGER NOT NULL,
                watched INTEGER NOT NULL DEFAULT 0
            )
            """)


def add_movie(db_path: Path, title: str, year: int, watched: bool = False) -> int:
    """Add a movie to the movies db. Blank titles and movies before 1888 raise ValueError"""

    if title.strip() == "":
        raise ValueError(f"Invalid title: {title!r}")
    if year < 1888:
        raise ValueError(f"Invalid year: {year!r}")

    with sqlite3.connect(db_path) as conn:
        return conn.execute(
            "INSERT INTO movies (title, year, watched) VALUES (?, ?, ?)",
            (title, year, watched),
        ).lastrowid


def list_movies(db_path: Path, watched_only: bool = False) -> list[dict]:
    """Returns all movies in sorted order by year and then title. Can also show all movies that have been watched."""

    results = []
    with sqlite3.connect(db_path) as conn:
        if watched_only:
            rows = conn.execute(
                "SELECT id, title, year, watched FROM movies WHERE watched = True ORDER BY year, title"
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, title, year, watched FROM movies ORDER BY year, title"
            ).fetchall()
        for row_id, title, year, watched in rows:
            results.append(
                {"id": row_id, "title": title, "year": year, "watched": watched}
            )
    return results


def mark_watched(db_path: Path, movie_id: int) -> bool:
    """Update a movies watched field to True"""

    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("UPDATE movies SET watched = 1 WHERE id = ?", (movie_id,))
        return True if cursor.rowcount > 0 else False
