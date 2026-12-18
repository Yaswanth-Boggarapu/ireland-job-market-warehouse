# Power BI dashboard spec: Ireland AI/Data Job Market

Free route: Power BI Desktop (free download, Windows) or export marts to CSV and build
in Desktop. No Power BI Service licence needed to build and screenshot for portfolio.
Data source options: (a) CSV exports in `exports/` from local DuckDB run, (b) Snowflake
connector in Desktop during free trial (DirectQuery or Import).

## Pages
1. **Market overview** - KPI cards: Total Postings, Companies Hiring, Early-Career Share %,
   Median Days Live. Bar: postings by role family. Map/filled bar: postings by county.
   Slicers: week, role family, county, source site.
2. **Skill demand** - Bar sorted desc: postings mentioning skill + % of postings
   (mart_skill_demand). Matrix skill x role family. Note on page: title-keyword extraction.
3. **Who is hiring** - Table mart_company_hiring with conditional formatting data bars,
   drillthrough to posting list with job_url hyperlink.
4. **Trend** - Line: postings per week by role family (mart_role_demand_weekly),
   4-week rolling average measure.

## Design
Theme: `theme.json` in this folder. 16:9, one accent colour, data labels on bars only,
alt text on every visual, no pie charts, sort bars descending.
