"""Export marts to CSV for Power BI Desktop import. Requires local dbt-duckdb run first."""
import duckdb, pathlib
con = duckdb.connect('warehouse.duckdb', read_only=True)
out = pathlib.Path('exports'); out.mkdir(exist_ok=True)
for t in ['fact_job_posting','dim_company','dim_location','mart_skill_demand','mart_company_hiring','mart_role_demand_weekly']:
    con.execute(f"COPY (SELECT * FROM main_marts.{t}) TO '{out}/{t}.csv' (HEADER, DELIMITER ',')")
    print('exported', t)
