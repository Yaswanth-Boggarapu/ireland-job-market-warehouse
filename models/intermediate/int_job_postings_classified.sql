select *,
  case
    when lower(title) like '%machine learning%' or lower(title) like '%ml engineer%' or lower(title) like '%ai engineer%'
      or lower(title) like '%artificial intelligence%' or lower(title) like '%genai%' then 'AI/ML Engineering'
    when lower(title) like '%data engineer%' or lower(title) like '%analytics engineer%' then 'Data Engineering'
    when lower(title) like '%data scien%' then 'Data Science'
    when lower(title) like '%data analyst%' or lower(title) like '%business intelligence%' or lower(title) like '%bi %' then 'Data Analytics / BI'
    when lower(title) like '%software%' or lower(title) like '%developer%' then 'Software Engineering'
    else 'Other'
  end as role_family,
  case when lower(title) like '%intern%' or lower(title) like '%graduate%' or lower(title) like '%junior%' or lower(title) like '%associate%'
       then 'Early career' else 'Experienced / not stated' end as seniority_band,
  (scraped_at - date_posted) as days_live_at_scrape
from {{ ref('int_job_postings_deduped') }}
