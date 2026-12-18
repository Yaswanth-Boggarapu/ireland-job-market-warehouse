setup: ; pip install dbt-duckdb duckdb
seed: ; dbt seed --profiles-dir .
run: ; dbt run --profiles-dir .
test: ; dbt test --profiles-dir .
docs: ; dbt docs generate --profiles-dir .
export: ; python scripts/export_marts.py
all: seed run test docs
