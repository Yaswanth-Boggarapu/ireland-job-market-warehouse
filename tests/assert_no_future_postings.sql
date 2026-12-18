select * from {{ ref('fact_job_posting') }} where date_posted > scraped_at
