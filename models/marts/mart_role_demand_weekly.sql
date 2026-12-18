select cast(date_trunc('week', date_posted) as date) as week_start, role_family, seniority_band,
       count(*) as postings
from {{ ref('fact_job_posting') }} group by 1,2,3
