select skill_name, skill_category, count(distinct posting_id) as postings_mentioning,
       round(100.0 * count(distinct posting_id) / (select count(*) from {{ ref('fact_job_posting') }}), 1) as pct_of_postings
from {{ ref('int_job_skills') }} group by 1,2
