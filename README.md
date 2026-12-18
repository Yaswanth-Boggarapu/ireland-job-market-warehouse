# Ireland AI/Data Job Market Warehouse (dbt + Snowflake + Power BI)

Portfolio proof project closing three recurring skill gaps (Snowflake, dbt, Power BI)
using real data from my Automated Job Market Scanner: 70 Irish AI/data postings
scraped 2026-12-16 (LinkedIn/gradireland), seeded in `seeds/raw_job_postings.csv`.

## What is built and verified locally
- dbt project: staging -> intermediate -> marts, macros, schema tests
  (unique/not_null/relationships/accepted_values), singular tests, SCD snapshot, docs.
- Star schema: fact_job_posting + dim_company + dim_location, plus skill-demand,
  company-hiring and weekly role-demand marts.
- Runs free locally on DuckDB (`make all`); identical models target Snowflake.

## Ready to run, not yet executed (honest status)
- `snowflake/` DDL: warehouse/roles, VARIANT landing + COPY, streams/tasks, analytics.
  Awaits a Snowflake free trial; no account created.
- `powerbi/` PBIP project (4 pages, 14 visuals, 10 DAX measures, data embedded),
  dashboard spec, star-schema model, theme, build checklist. Open
  `powerbi/IrelandJobMarket/IrelandJobMarket.pbip` in Power BI Desktop (Windows, free);
  not yet Desktop-verified or saved as .pbix.

## Quickstart
```bash
pip install dbt-duckdb duckdb
cp profiles.yml.example profiles.yml   # dev target = DuckDB, no account
make all                               # seed, run, test, docs
python scripts/export_marts.py         # CSVs for Power BI Desktop
```
See docs/architecture.md, docs/resume-bullets.md (honesty gate), docs/next-steps-free-tiers.md.
