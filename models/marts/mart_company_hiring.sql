select c.company_name, count(*) as postings, count(distinct f.role_family) as role_families,
       min(f.date_posted) as first_posted, max(f.date_posted) as last_posted
from {{ ref('fact_job_posting') }} f join {{ ref('dim_company') }} c using (company_key)
group by 1
