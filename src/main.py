"""Базовый запуск системы учета активов."""

from pathlib import Path

from dal.database import get_assets, initialize_database


ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = ROOT / "database" / "assets.db"


def main() -> None:
    initialize_database(DATABASE_PATH)
    assets = get_assets(DATABASE_PATH)
    print(f"Записей в реестре: {len(assets)}")
    for asset in assets:
        print(f"{asset[2]} | {asset[1]} | {asset[3]} | {asset[4]}")


if __name__ == "__main__":
    main()
