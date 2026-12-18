-- Skill mentions extracted from the title against a governed dictionary.
-- Honest limitation: sample seed has no description text, so this is title-only.
-- When descriptions are loaded, point match_text at title || ' ' || description.
select p.posting_id, s.skill_name, s.skill_category, 'title_keyword' as extraction_method
from {{ ref('int_job_postings_classified') }} p
join {{ ref('stg_skill_dictionary') }} s
  on lower(p.title) like '%' || s.match_pattern || '%'
