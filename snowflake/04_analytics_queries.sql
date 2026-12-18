-- Skill demand, hiring velocity, time-travel demo
select skill_name, postings_mentioning, pct_of_postings from job_market.marts.mart_skill_demand order by 2 desc;
select company_name, postings from job_market.marts.mart_company_hiring order by 2 desc limit 15;
-- select count(*) from job_market.marts.fact_job_posting at (offset => -3600); -- 1h ago (Time Travel)
