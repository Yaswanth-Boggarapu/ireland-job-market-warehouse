-- Semi-structured landing zone: scanner JSON lands as VARIANT, then flattened.
create or replace table job_market.raw.job_postings_json (payload variant, loaded_at timestamp_ntz default current_timestamp());
create or replace file format job_market.raw.json_ff type=json strip_outer_array=true;
-- create stage job_market.raw.scanner_stage file_format=job_market.raw.json_ff;
-- copy into job_market.raw.job_postings_json from @job_market.raw.scanner_stage on_error='skip_file';
create or replace view job_market.raw.job_postings_flat as
select payload:id::string as posting_id, payload:site::string as source_site,
       payload:title::string as title, payload:company::string as company,
       payload:location::string as location_raw, payload:date_posted::date as date_posted,
       payload:exp_label::string as experience_label, payload:job_url::string as job_url
from job_market.raw.job_postings_json;
-- Dedupe with QUALIFY (Snowflake idiom, also used in dbt intermediate model)
select * from job_market.raw.job_postings_flat
qualify row_number() over (partition by posting_id order by date_posted) = 1;
