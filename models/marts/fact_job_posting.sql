select p.posting_id, md5(lower(p.company_name)) as company_key, md5(lower(p.county)) as location_key,
       p.title, p.role_family, p.seniority_band, p.experience_label, p.source_site,
       p.date_posted, p.scraped_at, p.days_live_at_scrape, p.job_url, 1 as posting_count
from {{ ref('int_job_postings_classified') }} p
