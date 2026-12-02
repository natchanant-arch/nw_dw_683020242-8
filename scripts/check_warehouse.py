"""Check warehouse row counts and sales totals against the project criteria."""

from decimal import Decimal
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "northwind.duckdb"

EXPECTED_COUNTS = {
    "dim_customer": 29,
    "dim_employee": 9,
    "dim_product": 45,
    "dim_shipper": 4,
    "dim_date": 1461,
    "fact_sales": 2213,
}
EXPECTED_SALES = {
    "current": Decimal("68137.00"),
    "legacy": Decimal("874560.65"),
}


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    with duckdb.connect(str(DB_PATH), read_only=True) as connection:
        for table, expected_count in EXPECTED_COUNTS.items():
            actual_count = connection.execute(
                f"select count(*) from main_warehouse.{table}"
            ).fetchone()[0]
            if actual_count != expected_count:
                raise AssertionError(
                    f"{table}: expected {expected_count} rows, found {actual_count}"
                )
            print(f"PASS {table}: {actual_count} rows")

        actual_sales = dict(
            connection.execute(
                """
                select source_system, cast(sum(net_amount) as decimal(18, 2))
                from main_warehouse.fact_sales
                group by source_system
                """
            ).fetchall()
        )
        for source_system, expected_amount in EXPECTED_SALES.items():
            actual_amount = actual_sales.get(source_system)
            if actual_amount != expected_amount:
                raise AssertionError(
                    f"{source_system} sales: expected {expected_amount}, "
                    f"found {actual_amount}"
                )
            print(f"PASS {source_system} sales: {actual_amount}")

        total_sales = sum(actual_sales.values(), Decimal("0.00"))
        expected_total = sum(EXPECTED_SALES.values(), Decimal("0.00"))
        if total_sales != expected_total:
            raise AssertionError(
                f"Total sales: expected {expected_total}, found {total_sales}"
            )
        print(f"PASS total sales: {total_sales}")


if __name__ == "__main__":
    main()
