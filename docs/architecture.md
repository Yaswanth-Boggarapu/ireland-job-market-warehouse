# Architecture
Scanner (Python, GitHub Actions) -> raw JSON/CSV -> Snowflake RAW (VARIANT) or local DuckDB
-> dbt staging (clean, county parse, content hash) -> intermediate (dedupe QUALIFY,
role/seniority classification, skill extraction vs governed dictionary) -> marts
(star schema fact/dims + skill/company/weekly aggregates, dbt tests + snapshot SCD)
-> Power BI (star schema, DAX measures, 4-page dashboard).
Local dev target is DuckDB so the whole pipeline runs free with no accounts; the same
dbt models compile against Snowflake (profiles.yml.example) because SQL is kept portable.
