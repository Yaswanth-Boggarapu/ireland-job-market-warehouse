with source as (select * from {{ ref('raw_job_postings') }})
select
    posting_id,
    lower({{ clean_text('source_site') }}) as source_site,
    {{ clean_text('title') }} as title,
    {{ clean_text('company') }} as company_name,
    {{ clean_text('location_raw') }} as location_raw,
    {{ county_from_location('location_raw') }} as county,
    cast(date_posted as date) as date_posted,
    cast(scraped_at as date) as scraped_at,
    {{ clean_text('job_type') }} as job_type,
    coalesce({{ clean_text('experience_label') }}, 'Not stated') as experience_label,
    {{ clean_text('salary_raw') }} as salary_raw,
    {{ clean_text('job_url') }} as job_url,
    md5(lower(coalesce(title,'') || '|' || coalesce(company,'') || '|' || coalesce(location_raw,''))) as content_hash
from source
where posting_id is not null and title is not null
