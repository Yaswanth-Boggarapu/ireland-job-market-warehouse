#!/usr/bin/env python3
"""Generate IrelandJobMarket PBIP (TMDL semantic model + PBIR report) from ../exports CSVs.
Data is embedded as Power Query #table literals so the project opens anywhere with no path setup.
Regenerate after `make export`: python3 powerbi/build_pbip.py
"""
import csv, hashlib, json, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "powerbi" / "IrelandJobMarket"
NAME = "IrelandJobMarket"

# table -> {column: (tmdl_type, m_type, format_or_None, hidden)}
TABLES = {
 "fact_job_posting": {"posting_id":("string","text",None,True),"company_key":("string","text",None,True),
  "location_key":("string","text",None,True),"title":("string","text",None,False),
  "role_family":("string","text",None,False),"seniority_band":("string","text",None,False),
  "experience_label":("string","text",None,False),"source_site":("string","text",None,False),
  "date_posted":("dateTime","date","yyyy-mm-dd",False),"scraped_at":("dateTime","date","yyyy-mm-dd",True),
  "days_live_at_scrape":("int64","Int64.Type","0",False),"job_url":("string","text",None,False),
  "posting_count":("int64","Int64.Type","0",True)},
 "dim_company": {"company_key":("string","text",None,True),"company_name":("string","text",None,False),
  "postings_seen":("int64","Int64.Type","0",False),"first_seen":("dateTime","date","yyyy-mm-dd",False),
  "last_seen":("dateTime","date","yyyy-mm-dd",False)},
 "dim_location": {"location_key":("string","text",None,True),"county":("string","text",None,False),
  "postings_seen":("int64","Int64.Type","0",False)},
 "mart_skill_demand": {"skill_name":("string","text",None,False),"skill_category":("string","text",None,False),
  "postings_mentioning":("int64","Int64.Type","0",False),"pct_of_postings":("double","number","0.0",False)},
 "mart_company_hiring": {"company_name":("string","text",None,False),"postings":("int64","Int64.Type","0",False),
  "role_families":("int64","Int64.Type","0",False),"first_posted":("dateTime","date","yyyy-mm-dd",False),
  "last_posted":("dateTime","date","yyyy-mm-dd",False)},
 "mart_role_demand_weekly": {"week_start":("dateTime","date","yyyy-mm-dd",False),
  "role_family":("string","text",None,False),"seniority_band":("string","text",None,False),
  "postings":("int64","Int64.Type","0",False)},
}
MEASURES = {
 "fact_job_posting": [
  ("Total Postings","SUM(fact_job_posting[posting_count])","#,0"),
  ("Companies Hiring","DISTINCTCOUNT(fact_job_posting[company_key])","#,0"),
  ("Early Career Postings",'CALCULATE([Total Postings], fact_job_posting[seniority_band] = "Early career")',"#,0"),
  ("Early Career Share %","DIVIDE([Early Career Postings], [Total Postings])","0.0%"),
  ("Median Days Live","MEDIAN(fact_job_posting[days_live_at_scrape])","0"),
  ("Top Role Family",'VAR t = TOPN(1, VALUES(fact_job_posting[role_family]), [Total Postings]) RETURN CONCATENATEX(t, fact_job_posting[role_family], ", ")',None),
 ],
 "mart_skill_demand": [("Skill Postings","SUM(mart_skill_demand[postings_mentioning])","#,0"),
  ("Skill Share %","DIVIDE(SUM(mart_skill_demand[postings_mentioning]), CALCULATE(SUM(fact_job_posting[posting_count]), ALL(fact_job_posting)))","0.0%")],
 "mart_company_hiring": [("Company Postings","SUM(mart_company_hiring[postings])","#,0")],
 "mart_role_demand_weekly": [("Weekly Postings","SUM(mart_role_demand_weekly[postings])","#,0")],
}

def mval(v, mtype):
    if v is None or v == "": return "null"
    if mtype == "date":
        y,m,d = v[:10].split("-"); return f"#date({int(y)},{int(m)},{int(d)})"
    if mtype in ("Int64.Type","number"): return v
    return '"' + v.replace('"','""') + '"'

def table_tmdl(tname, cols):
    rows = list(csv.DictReader(open(ROOT/"exports"/f"{tname}.csv", newline="", encoding="utf-8")))
    L = [f"table {tname}", "\tlineageTag: " + hashlib.md5(tname.encode()).hexdigest(), ""]
    for c,(tt,mt,fmt,hid) in cols.items():
        L += [f"\tcolumn {c}", f"\t\tdataType: {tt}"]
        if fmt: L.append(f"\t\tformatString: {fmt}")
        if hid: L.append("\t\tisHidden")
        L += [f"\t\tsourceColumn: {c}", "\t\tsummarizeBy: none", ""]
    for mname, dax, fmt in MEASURES.get(tname, []):
        L += [f"\tmeasure '{mname}' = {dax}"]
        if fmt: L.append(f"\t\tformatString: {fmt}")
        L.append("")
    types = ", ".join(f"{c} = {mt}" for c,(tt,mt,fmt,hid) in cols.items())
    body = ",\n\t\t\t\t".join("{" + ", ".join(mval(r[c], mt) for c,(tt,mt,fmt,hid) in cols.items()) + "}" for r in rows)
    L += [f"\tpartition {tname} = m", "\t\tmode: import", "\t\tsource =", "\t\t\tlet",
          f"\t\t\t\tSource = #table(type table [{types}], {{",
          "\t\t\t\t" + body, "\t\t\t\t})", "\t\t\tin", "\t\t\t\tSource", ""]
    return "\n".join(L), len(rows)

def wid(s): return hashlib.md5(s.encode()).hexdigest()[:20]
def col(t,c): return {"field":{"Column":{"Expression":{"SourceRef":{"Entity":t}},"Property":c}},"queryRef":f"{t}.{c}","nativeQueryRef":c,"active":True}
def mea(t,m): return {"field":{"Measure":{"Expression":{"SourceRef":{"Entity":t}},"Property":m}},"queryRef":f"{t}.{m}","nativeQueryRef":m}
def lit(v): return {"expr":{"Literal":{"Value":v}}}
def visual(name, vtype, x,y,w,h, buckets, title, sort=None, objects=None):
    q = {"queryState":{k:{"projections":v} for k,v in buckets.items()}}
    if sort: q["sortDefinition"] = {"sort":[{"field":sort[0]["field"],"direction":sort[1]}],"isDefaultSort":True}
    vis = {"visualType":vtype,"query":q,"drillFilterOtherVisuals":True}
    if objects: vis["objects"] = objects
    vis["visualContainerObjects"] = {"title":[{"properties":{"show":lit("true"),"text":lit(f"'{title}'"),"fontSize":lit("14D")}}]}
    return {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.5.0/schema.json",
            "name":wid(name),"position":{"x":x,"y":y,"z":0,"height":h,"width":w,"tabOrder":0},"visual":vis}

F="fact_job_posting"
PAGES = [
 ("Market overview", [
   visual("c1","cardVisual",20,20,300,150,{"Data":[mea(F,"Total Postings")]},"Total Postings"),
   visual("c2","cardVisual",340,20,300,150,{"Data":[mea(F,"Companies Hiring")]},"Companies Hiring"),
   visual("c3","cardVisual",660,20,300,150,{"Data":[mea(F,"Early Career Share %")]},"Early Career Share %"),
   visual("c4","cardVisual",980,20,280,150,{"Data":[mea(F,"Median Days Live")]},"Median Days Live"),
   visual("b1","clusteredBarChart",20,190,610,330,{"Category":[col(F,"role_family")],"Y":[mea(F,"Total Postings")]},"Postings by Role Family",sort=(mea(F,"Total Postings"),"Descending")),
   visual("b2","clusteredBarChart",650,190,610,330,{"Category":[col("dim_location","county")],"Y":[mea(F,"Total Postings")]},"Postings by County",sort=(mea(F,"Total Postings"),"Descending")),
   visual("s1","slicer",20,540,400,160,{"Values":[col(F,"role_family")]},"Role Family"),
   visual("s2","slicer",440,540,400,160,{"Values":[col("dim_location","county")]},"County"),
   visual("s3","slicer",860,540,400,160,{"Values":[col(F,"source_site")]},"Source Site"),
 ]),
 ("Skill demand", [
   visual("sk1","clusteredBarChart",20,20,760,680,{"Category":[col("mart_skill_demand","skill_name")],"Y":[mea("mart_skill_demand","Skill Postings")]},"Postings Mentioning Skill (title keywords)",sort=(mea("mart_skill_demand","Skill Postings"),"Descending")),
   visual("sk2","tableEx",800,20,460,680,{"Values":[col("mart_skill_demand","skill_name"),col("mart_skill_demand","skill_category"),col("mart_skill_demand","postings_mentioning"),col("mart_skill_demand","pct_of_postings")]},"Skill Demand Detail",sort=(col("mart_skill_demand","postings_mentioning"),"Descending")),
 ]),
 ("Who is hiring", [
   visual("wh1","tableEx",20,20,1240,680,{"Values":[col("mart_company_hiring","company_name"),col("mart_company_hiring","postings"),col("mart_company_hiring","role_families"),col("mart_company_hiring","first_posted"),col("mart_company_hiring","last_posted")]},"Companies Hiring",sort=(col("mart_company_hiring","postings"),"Descending")),
 ]),
 ("Trend", [
   visual("tr1","lineChart",20,20,1240,460,{"Category":[col("mart_role_demand_weekly","week_start")],"Y":[mea("mart_role_demand_weekly","Weekly Postings")],"Series":[col("mart_role_demand_weekly","role_family")]},"Postings per Week by Role Family",sort=(col("mart_role_demand_weekly","week_start"),"Ascending")),
   visual("tr2","tableEx",20,500,1240,200,{"Values":[col("mart_role_demand_weekly","week_start"),col("mart_role_demand_weekly","role_family"),col("mart_role_demand_weekly","seniority_band"),col("mart_role_demand_weekly","postings")]},"Weekly Detail",sort=(col("mart_role_demand_weekly","week_start"),"Ascending")),
 ]),
]

def write(p, content):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content if isinstance(content,str) else json.dumps(content,indent=2)+"\n", encoding="utf-8")

if OUT.exists(): shutil.rmtree(OUT)
sm = OUT/f"{NAME}.SemanticModel"; rp = OUT/f"{NAME}.Report"
write(OUT/f"{NAME}.pbip", {"version":"1.0","artifacts":[{"report":{"path":f"{NAME}.Report"}}],"settings":{"enableAutoRecovery":True}})
write(sm/"definition.pbism", {"version":"4.0","settings":{}})
write(sm/"definition"/"database.tmdl", f"database {NAME}\n\tcompatibilityLevel: 1604\n")
refs = "\n".join(f"ref table {t}" for t in TABLES)
write(sm/"definition"/"model.tmdl",
 "model Model\n\tculture: en-IE\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tdiscourageImplicitMeasures: true\n\tsourceQueryCulture: en-IE\n\n"+refs+"\n")
write(sm/"definition"/"relationships.tmdl",
 "relationship fact_company\n\tfromColumn: fact_job_posting.company_key\n\ttoColumn: dim_company.company_key\n\n"
 "relationship fact_location\n\tfromColumn: fact_job_posting.location_key\n\ttoColumn: dim_location.location_key\n")
counts={}
for t,cols in TABLES.items():
    txt,n = table_tmdl(t,cols); counts[t]=n
    write(sm/"definition"/"tables"/f"{t}.tmdl", txt)
write(rp/"definition.pbir", {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
 "version":"4.0","datasetReference":{"byPath":{"path":f"../{NAME}.SemanticModel"}}})
theme = json.loads((ROOT/"powerbi"/"theme.json").read_text())
write(rp/"definition"/"report.json", {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.1.0/schema.json",
 "themeCollection":{"baseTheme":{"name":"CY25SU11","reportVersionAtImport":{"visual":"2.5.0","report":"3.1.0","page":"2.0.0"},"type":"SharedResources"},
 "customTheme":{"name":"JobMarket","reportVersionAtImport":{"visual":"2.5.0","report":"3.1.0","page":"2.0.0"},"type":"RegisteredResources"}},
 "resourcePackages":[{"name":"SharedResources","type":"SharedResources","items":[{"name":"CY25SU11","path":"BaseThemes/CY25SU11.json","type":"BaseTheme"}]},
 {"name":"RegisteredResources","type":"RegisteredResources","items":[{"name":"JobMarket","path":"JobMarket.json","type":"CustomTheme"}]}],
 "settings":{"useStylableVisualContainerHeader":True,"exportDataMode":"AllowSummarized","defaultDrillFilterOtherVisuals":True,"allowChangeFilterTypes":True,"useEnhancedTooltips":True,"useDefaultAggregateDisplayName":True}})
write(rp/"StaticResources"/"RegisteredResources"/"JobMarket.json", theme)
write(rp/"definition"/"version.json", {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json","version":"2.0.0"})
page_ids=[]
for title, visuals in PAGES:
    pid = wid("page:"+title); page_ids.append(pid)
    write(rp/"definition"/"pages"/pid/"page.json", {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
     "name":pid,"displayName":title,"displayOption":"FitToPage","height":720,"width":1280})
    for v in visuals:
        write(rp/"definition"/"pages"/pid/"visuals"/v["name"]/"visual.json", v)
write(rp/"definition"/"pages"/"pages.json", {"$schema":"https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
 "pageOrder":page_ids,"activePageName":page_ids[0]})
print("rows:",counts); print("pages:",len(PAGES),"visuals:",sum(len(v) for _,v in PAGES)); print("out:",OUT)
