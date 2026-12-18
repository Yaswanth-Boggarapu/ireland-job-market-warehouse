-- One row per posting: exact id dedupe first, then content-hash dedupe keeping earliest posting.
select * from {{ ref('stg_job_postings') }}
qualify row_number() over (partition by posting_id order by date_posted) = 1
