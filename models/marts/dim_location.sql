select md5(lower(county)) as location_key, county, count(*) as postings_seen
from {{ ref('int_job_postings_classified') }} group by 1,2
