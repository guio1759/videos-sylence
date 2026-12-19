import json, urllib.request, re, time
M = {"BRA":"south-america/br","ARG":"south-america/ar","URY":"south-america/uy","CHL":"south-america/ci","COL":"south-america/co","MEX":"north-america/mx",
"USA":"north-america/us","CAN":"north-america/ca","PRT":"europe/po","ESP":"europe/sp","FRA":"europe/fr","ITA":"europe/it","DEU":"europe/gm","GBR":"europe/uk",
"NLD":"europe/nl","BEL":"europe/be","HRV":"europe/hr","CHE":"europe/sz","NOR":"europe/no","RUS":"central-asia/rs","TUR":"middle-east/tu","EGY":"africa/eg",
"MAR":"africa/mo","NGA":"africa/ni","ZAF":"africa/sf","SAU":"middle-east/sa","IND":"south-asia/in","CHN":"east-n-southeast-asia/ch","JPN":"east-n-southeast-asia/ja",
"KOR":"east-n-southeast-asia/ks","AUS":"australia-oceania/as","JAM":"central-america-n-caribbean/jm"}
out = {}
def g(d, *ks):
    for k in ks:
        if not isinstance(d, dict) or k not in d: return None
        d = d[k]
    return d
for c, p in M.items():
    d = json.load(urllib.request.urlopen(f"https://raw.githubusercontent.com/factbook/factbook.json/master/{p}.json", timeout=60))
    geo = d.get("Geography", {})
    alt = g(geo, "Elevation", "highest point", "text") or ""
    area = g(geo, "Area", "total ", "text") or g(geo, "Area", "total", "text") or ""
    pop = g(d, "People and Society", "Population", "total", "text") or g(d, "People and Society", "Population", "text") or ""
    out[c] = {"alto_fb": alt, "area_fb": area, "pop_fb": pop}
    print(c, "|", alt[:70], "|", area[:30], "|", str(pop)[:40])
json.dump(out, open("fb.json", "w"), indent=1, ensure_ascii=False)
