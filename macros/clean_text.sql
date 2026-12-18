{% macro clean_text(col) %} nullif(trim(cast({{ col }} as varchar)), '') {% endmacro %}
{% macro county_from_location(col) %}
  case
    when lower({{ col }}) like '%dublin%' then 'Dublin'
    when lower({{ col }}) like '%cork%' then 'Cork'
    when lower({{ col }}) like '%galway%' then 'Galway'
    when lower({{ col }}) like '%limerick%' then 'Limerick'
    when lower({{ col }}) like '%waterford%' then 'Waterford'
    when lower({{ col }}) like '%kildare%' then 'Kildare'
    when lower({{ col }}) like '%remote%' then 'Remote'
    else 'Other / Ireland'
  end
{% endmacro %}
