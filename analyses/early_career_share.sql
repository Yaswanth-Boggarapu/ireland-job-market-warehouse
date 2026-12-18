select seniority_band, count(*) as postings,
       round(100.0*count(*)/sum(count(*)) over (),1) as pct
from {{ ref('fact_job_posting') }} group by 1
