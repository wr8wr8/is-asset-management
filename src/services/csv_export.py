"""Экспорт реестра оборудования в CSV."""

import csv
from pathlib import Path
from typing import Sequence


HEADERS = ("ID", "Наименование", "Инвентарный номер", "Категория", "Статус")


def export_assets(assets: Sequence[tuple[int, str, str, str, str]], destination: Path) -> int:
    """Сохранить список активов в CSV и вернуть количество выгруженных строк."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8-sig", newline="") as csv_file:
        writer = csv.writer(csv_file, delimiter=";")
        writer.writerow(HEADERS)
        writer.writerows(assets)
    return len(assets)
