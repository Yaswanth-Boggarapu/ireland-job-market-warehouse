# Interview talking points
- Why dbt layers: staging = rename/clean only, intermediate = business logic, marts = BI-ready.
- Tests: unique/not_null/relationships/accepted_values + singular tests; fail the build on bad data.
- Snowflake specifics: VARIANT + flatten, QUALIFY dedupe, streams/tasks incremental,
  Time Travel, warehouse auto-suspend for cost, clustering only at scale.
- Power BI: star schema over flat tables, measures vs calculated columns, DIVIDE for safe %,
  date table + time intelligence, Import vs DirectQuery trade-off.
- Known limitation to state unprompted: skill extraction is title-keyword only in sample;
  production version matches against full descriptions with a governed dictionary.
