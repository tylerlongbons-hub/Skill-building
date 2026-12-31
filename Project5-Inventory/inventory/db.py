from pathlib import Path
from sqlalchemy import Engine, create_engine
from .models import Base


def create_db(db_path: Path) -> Engine:
    """Create a SQLite engine and is safe to call twice"""

    engine = create_engine(f"sqlite:///{db_path}")
    Base.metadata.create_all(engine)
    return engine
