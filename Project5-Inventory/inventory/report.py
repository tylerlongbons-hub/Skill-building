from sqlalchemy import Engine
from .service import catergory_summary


def format_report(engine: Engine) -> str:
    categories = catergory_summary(engine)
    report = []
    if categories == []:
        return "No categories found."
    for cat in categories:
        report.append(
            f"{cat["name"]}: {cat["item_count"]} items (${cat["total_value"]:.2f})"
        )
    return "\n".join(report)
