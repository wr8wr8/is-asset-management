"""Создание и чтение базы данных учета активов."""

import sqlite3
from pathlib import Path


SCHEMA = """
CREATE TABLE IF NOT EXISTS assets (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    inventory_number TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    status TEXT NOT NULL
)
"""


def initialize_database(path: Path) -> None:
    """Создать таблицу активов и добавить начальные данные, если она пуста."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.execute(SCHEMA)
        count = connection.execute("SELECT COUNT(*) FROM assets").fetchone()[0]
        if count == 0:
            connection.executemany(
                "INSERT INTO assets (name, inventory_number, category, status) VALUES (?, ?, ?, ?)",
                [
                    ("Ноутбук Lenovo ThinkPad", "INV-001", "Компьютерная техника", "В эксплуатации"),
                    ("Принтер HP LaserJet", "INV-002", "Оргтехника", "В эксплуатации"),
                    ("Монитор Dell 24\"", "INV-003", "Компьютерная техника", "На складе"),
                ],
            )


def get_assets(path: Path) -> list[tuple[int, str, str, str, str]]:
    """Вернуть все записи реестра в порядке инвентарного номера."""
    with sqlite3.connect(path) as connection:
        return connection.execute(
            "SELECT id, name, inventory_number, category, status "
            "FROM assets ORDER BY inventory_number"
        ).fetchall()
