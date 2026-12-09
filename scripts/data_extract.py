"""
E + L ของ ELT: อ่านไฟล์ CSV ของ Northwind จาก 2 ระบบ แล้วโหลดเข้า DuckDB

python scripts/data_extract.py

ผลลัพธ์: ไฟล์ northwind.duckdb ที่มี schema ชื่อ raw และตาราง 9 ตาราง (จากระบบขายปัจจุบัน 7 และระบบขายเดิม 2)
รันซ้ำได้กี่ครั้งก็ได้ (CREATE OR REPLACE) ผลลัพธ์เหมือนเดิมทุกครั้ง
"""
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "raw_data"
DB_PATH = ROOT / "northwind.duckdb"

# ตารางใน schema raw → ไฟล์ต้นทาง (มาจาก 2 ระบบ)
SOURCES = {
    # แหล่ง A: ระบบขายปัจจุบัน
    "customer": "raw/customer.csv",
    "employees": "raw/employees.csv",
    "order_details": "raw/order_details.csv",
    "orders": "raw/orders.csv",
    "products": "raw/products.csv",
    "shippers": "raw/shippers.csv",
    "suppliers": "raw/suppliers.csv",
    # แหล่ง B: ระบบขายเดิม (มีเฉพาะใบสั่งซื้อและรายการสินค้า)
    "legacy_orders": "legacy/orders.csv",
    "legacy_order_details": "legacy/order_details.csv",
}


def main() -> None:
    source_paths = {
        table: DATA_DIR / relative_path for table, relative_path in SOURCES.items()
    }
    missing_files = [path for path in source_paths.values() if not path.is_file()]
    if missing_files:
        missing = ", ".join(str(path) for path in missing_files)
        raise FileNotFoundError(f"ไม่พบไฟล์ต้นทาง: {missing}")

    con = duckdb.connect(str(DB_PATH))
    try:
        con.execute("CREATE SCHEMA IF NOT EXISTS raw")
        print(f"โหลดข้อมูลเข้า {DB_PATH.name}")

        for table, csv_path in source_paths.items():
            con.execute(
                    f"""
                    CREATE OR REPLACE TABLE raw.{table} AS
                    SELECT * FROM read_csv('{csv_path.as_posix()}', header = true)
                    """
            )
            row_count = con.execute(
                    f"SELECT COUNT(*) FROM raw.{table}"
            ).fetchone()[0]
            print(f" raw.{table:<22} {row_count:>6,} แถว")
    finally:
        con.close()

    print("เสร็จแล้ว — ขั้นต่อไป: dbt build")


if __name__ == "__main__":
    main()