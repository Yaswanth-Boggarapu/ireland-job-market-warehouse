select * from {{ ref('mart_skill_demand') }} order by postings_mentioning desc
