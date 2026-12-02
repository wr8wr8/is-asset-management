"""Демонстрационный запуск системы учета активов."""

from pathlib import Path

from dal.database import get_assets, initialize_database
from services.csv_export import export_assets


ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = ROOT / "database" / "assets.db"
CSV_PATH = ROOT / "database" / "assets.csv"


def main() -> None:
    initialize_database(DATABASE_PATH)
    assets = get_assets(DATABASE_PATH)
    exported = export_assets(assets, CSV_PATH)
    print(f"Записей в реестре: {len(assets)}")
    print(f"Выгружено в CSV: {exported}")
    print(f"CSV-отчет сохранен: {CSV_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
