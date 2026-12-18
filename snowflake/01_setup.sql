-- Run once in a Snowflake free trial (30 days, no card). Not run by this repo.
create warehouse if not exists transforming_wh warehouse_size=xsmall auto_suspend=60 auto_resume=true;
create database if not exists job_market;
create schema if not exists job_market.raw;
create schema if not exists job_market.staging;
create schema if not exists job_market.marts;
create role if not exists transformer;
grant usage on warehouse transforming_wh to role transformer;
grant all on database job_market to role transformer;
grant all on all schemas in database job_market to role transformer;
-- Cost guardrails
alter warehouse transforming_wh set statement_timeout_in_seconds = 300;
