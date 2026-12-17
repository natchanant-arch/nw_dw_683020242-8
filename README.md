# nw_dw_683020242-8

## **Command Line**

- Create python env. with the name .venv
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/data_extract.py
dbt debug --project-dir . --profiles-dir .
dbt build --project-dir . --profiles-dir .
python scripts/check_warehouse.py
dbt test        # ทุกการตรวจ
dbt test --select test_type:singular    # เฉพาะที่เขียนเองใน tests
dbt test --select test_type:generic     # เฉพาะแบบสําเร็จรูปใน .yml
dbt test --select fact_sales            # ทุกการตรวจที่อ้างถึง fact_sales
```

`dbt build` builds the staging views and warehouse tables, then runs their data
tests, including key uniqueness, expected row counts, source-system values,
date types, and product transformations.