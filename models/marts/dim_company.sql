select md5(lower(company_name)) as company_key, company_name,
       count(*) as postings_seen, min(date_posted) as first_seen, max(date_posted) as last_seen
from {{ ref('int_job_postings_classified') }} group by 1,2
