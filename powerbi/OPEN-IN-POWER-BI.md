# Open the dashboard

## Windows, Power BI Desktop (free)
1. Unzip `IrelandJobMarket-PBIP.zip` keeping folders intact.
2. Open `IrelandJobMarket/IrelandJobMarket.pbip` in Power BI Desktop.
   If double-click does not associate, Desktop > File > Open report > Browse.
3. Data is embedded (70 postings from exports, scraped 2026-12-16), so no path setup or sign-in is needed to view. Click Refresh if prompted.
4. Pages: Market overview, Skill demand, Who is hiring, Trend.
5. Screenshot each page, then File > Save As `.pbix` if you want a single file. Only claim Power BI on the resume after you have opened, checked and screenshotted it yourself.

## Web
Power BI Service needs a work/school account and licence to publish. The PBIP folder itself is a Desktop project; do not upload the folder to the web expecting it to render. Publish from Desktop after opening if your account allows.

## Regenerate with fresh data
Run `make export` in the repo root, then `python3 powerbi/build_pbip.py`. This rewrites the PBIP with embedded rows from `exports/*.csv`.

## Honesty notes
Skill demand is title-keyword extraction only. Median Days Live is high because some scraped postings were old. Role family Other is large because the seed is a broad scanner sweep, not only AI/data roles.
