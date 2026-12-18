{% snapshot job_posting_snapshot %}
{{ config(target_schema='snapshots', unique_key='posting_id', strategy='check',
          check_cols=['title','company_name','county','experience_label']) }}
select * from {{ ref('stg_job_postings') }}
{% endsnapshot %}
