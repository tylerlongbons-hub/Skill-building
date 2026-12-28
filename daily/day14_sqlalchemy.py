from pathlib import Path
from sqlalchemy import Engine, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models"""


class Task(Base):
    """A task stored in the tasks table"""

    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    done: Mapped[bool] = mapped_column(default=False)


def create_db(db_path: Path) -> Engine:
    """Create a SQLite engine and is safe to call twice"""

    engine = create_engine(f"sqlite:///{db_path}")
    Base.metadata.create_all(engine)
    return engine


def add_task(engine: Engine, title: str) -> int:
    """Insert a new Task, commit the task and return its id. Should throw ValueError if title is empty"""

    if title.strip() == "":
        raise ValueError(f"Invalid title: {title!r}")

    with Session(engine) as session:
        task = Task(title=title)
        session.add(task)
        session.commit()
        task_id = task.id

    return task_id


def list_tasks(engine: Engine, include_done: bool = True) -> list[dict]:
    """Return tasks ordered by Task.id ascending as list of dicts. If include_done is False return only the not done tasks"""

    tasks = []
    with Session(engine) as session:
        stmt = select(Task).order_by(Task.id)
        if include_done is False:
            stmt = stmt.where(Task.done.is_(False))
        tasks = session.scalars(stmt).all()
        return [
            {"id": task.id, "title": task.title, "done": task.done} for task in tasks
        ]


def complete_task(engine: Engine, task_id: int) -> bool:
    """Look up the task, return False if not found, otherwise set task.done to True, commit and return True"""

    with Session(engine) as session:
        task = session.get(Task, task_id)
        if task is None:
            return False

        task.done = True
        session.commit()
        return True


def delete_task(engine: Engine, task_id: int) -> bool:
    """Look up the task and return False if it is not found, otherwise delete the task, commit it and return True"""

    with Session(engine) as session:
        task = session.get(Task, task_id)
        if task is None:
            return False

        session.delete(task)
        session.commit()
        return True
