# nw_dw_683020242-8

## **Comand Line**

- Create python env. with the name .venv
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/data_extract.py
dbt debug --project-dir . --profiles-dir .
dbt build --project-dir . --profiles-dir .
python scripts/check_warehouse.py
```

`dbt build` creates the staging views and runs their data tests, including
primary-key checks, expected row counts, source-system values, date types, and
product transformations.