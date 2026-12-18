-- Incremental pattern to demo in trial: stream on raw, task merges new postings hourly.
create or replace stream job_market.raw.postings_stream on table job_market.raw.job_postings_json;
create or replace task job_market.raw.load_postings_task
  warehouse=transforming_wh schedule='60 minute'
  when system$stream_has_data('job_market.raw.postings_stream')
as insert into job_market.marts.fact_job_posting select * from job_market.raw.job_postings_flat;
-- alter task job_market.raw.load_postings_task resume;  -- enable only in trial
