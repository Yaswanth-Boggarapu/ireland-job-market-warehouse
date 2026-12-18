# Star schema for Power BI
fact_job_posting (posting_id PK, company_key FK, location_key FK, date_posted, role_family,
seniority_band, posting_count) -> dim_company, dim_location, and a Date table:
Date = CALENDAR(MIN(fact_job_posting[date_posted]), MAX(fact_job_posting[date_posted]))
Mark Date as date table; relate Date[Date] -> fact_job_posting[date_posted], single direction.
mart_skill_demand and mart_company_hiring load as standalone reporting tables.
Hide keys, rename fields to business names, set summarisation = Do Not Summarize on ids.
