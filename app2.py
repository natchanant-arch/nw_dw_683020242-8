from pathlib import Path

import duckdb
import streamlit as st

DATABASE_PATH = Path(__file__).resolve().with_name("northwind.duckdb")
DATABASE_CATALOG = "northwind"
LAYER_SCHEMAS = {
    "raw": "raw",
    "staging": "main_staging",
    "warehouse": "main_warehouse",
}
LAYER_LABELS = {
    "raw": "Raw · ข้อมูลต้นทาง",
    "staging": "Staging · ข้อมูลที่ผ่านการเตรียม",
    "warehouse": "Warehouse · คลังข้อมูล",
}
LAYER_DESCRIPTIONS = {
    "raw": "ข้อมูลที่นำเข้าจากไฟล์ต้นทาง โดยยังคงรูปแบบเดิม",
    "staging": "ข้อมูลที่ปรับชื่อคอลัมน์และชนิดข้อมูลให้พร้อมใช้งาน",
    "warehouse": "ตารางมิติและตารางข้อเท็จจริงสำหรับการวิเคราะห์",
}

st.set_page_config(
    page_title="Northwind Data Warehouse",
    page_icon="📊",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp,
    [data-testid="stHeader"],
    [data-testid="stSidebar"] {
        background-color: #FFFAFA;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<div style='text-align:left; margin:0 0 1.5rem; padding:0'>"
    "<h2 style='font-size:42px; margin:0 0 0.25rem; color:#DDA0DD'>"
    "Hello world</h2>"
    "<p style='font-size:32px'>This is my first Streamlit app</p>"
    "<p style='font-size:30px'>Miss Natchanan Thongsuk · ID "
    "<span style='color:#DDA0DD'>683020242-8</span></p></div>",
    unsafe_allow_html=True,
)


def quote_identifier(identifier: str) -> str:
    return '"' + identifier.replace('"', '""') + '"'


def get_layer_tables(
    connection: duckdb.DuckDBPyConnection,
) -> dict[str, list[dict[str, str | int]]]:
    layer_tables: dict[str, list[dict[str, str | int]]] = {}
    for layer, schema in LAYER_SCHEMAS.items():
        table_names = [
            row[0]
            for row in connection.execute(
                "SELECT table_name FROM information_schema.tables "
                "WHERE table_schema = ? ORDER BY table_name",
                [schema],
            ).fetchall()
        ]
        layer_tables[layer] = [
            {
                "ตาราง": table_name,
                "จำนวนแถว": connection.execute(
                    f"SELECT COUNT(*) FROM "
                    f"{quote_identifier(DATABASE_CATALOG)}."
                    f"{quote_identifier(schema)}."
                    f"{quote_identifier(table_name)}"
                ).fetchone()[0],
            }
            for table_name in table_names
        ]
    return layer_tables


def render_dashboard(connection: duckdb.DuckDBPyConnection) -> None:
    warehouse_schema = (
        f"{quote_identifier(DATABASE_CATALOG)}."
        f"{quote_identifier(LAYER_SCHEMAS['warehouse'])}"
    )
    fact_table = f"{warehouse_schema}.fact_sales"
    customer_table = f"{warehouse_schema}.dim_customer"
    product_table = f"{warehouse_schema}.dim_product"

    st.title("📊 Northwind Data Warehouse")
    st.caption(
        "สำรวจคลังข้อมูลการขายจากระบบปัจจุบันและระบบเดิม "
        "ผ่านโครงสร้าง Star Schema"
    )

    sales_total, order_total, customer_total, product_total = st.columns(4)
    net_sales = connection.execute(
        f"SELECT COALESCE(SUM(net_amount), 0) FROM {fact_table}"
    ).fetchone()[0]
    order_count = connection.execute(
        f"""
        SELECT COUNT(*)
        FROM (
            SELECT DISTINCT source_system, order_id
            FROM {fact_table}
        )
        """
    ).fetchone()[0]
    customer_count = connection.execute(
        f"SELECT COUNT(*) FROM {customer_table}"
    ).fetchone()[0]
    product_count = connection.execute(
        f"SELECT COUNT(*) FROM {product_table}"
    ).fetchone()[0]

    sales_total.metric("ยอดขายสุทธิรวม", f"฿{net_sales:,.2f}")
    order_total.metric("จำนวนใบสั่งซื้อ", f"{order_count:,}")
    customer_total.metric("จำนวนลูกค้า", f"{customer_count:,}")
    product_total.metric("จำนวนสินค้า", f"{product_count:,}")

    st.divider()
    st.subheader("ภาพรวมตารางในแต่ละชั้นข้อมูล")
    layer_tables = get_layer_tables(connection)
    layer_columns = st.columns(3)
    for column, (layer, table_rows) in zip(
        layer_columns,
        layer_tables.items(),
        strict=True,
    ):
        with column:
            st.markdown(f"#### {LAYER_LABELS[layer]}")
            st.caption(LAYER_DESCRIPTIONS[layer])
            st.caption(f"{len(table_rows)} ตาราง")
            st.dataframe(
                table_rows,
                width="stretch",
                hide_index=True,
            )


if not DATABASE_PATH.is_file():
    st.error(
        "ไม่พบไฟล์ northwind.duckdb "
        "กรุณาสร้างคลังข้อมูลก่อนด้วยคำสั่ง dbt build"
    )
    st.stop()

connection = duckdb.connect(str(DATABASE_PATH), read_only=True)
try:
    render_dashboard(connection)
finally:
    connection.close()
