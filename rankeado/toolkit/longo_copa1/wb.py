import json, urllib.request, time
C = "BRA ARG URY CHL COL MEX USA CAN PRT ESP FRA ITA DEU GBR NLD BEL HRV CHE NOR RUS TUR EGY MAR NGA ZAF SAU IND CHN JPN KOR AUS JAM".split()
IND = {"pop": "SP.POP.TOTL", "area": "AG.SRF.TOTL.K2", "pib": "NY.GDP.MKTP.CD", "pibpc": "NY.GDP.PCAP.CD", "vida": "SP.DYN.LE00.IN"}
out = {}
for k, ind in IND.items():
    u = f"https://api.worldbank.org/v2/country/{';'.join(C)}/indicator/{ind}?format=json&date=2019:2025&per_page=500"
    for tent in range(5):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "RankeadoBR/1.0"}), timeout=150))[1]; break
        except Exception as e: print("retry", k, e); time.sleep(10)
    for r in d:
        c = r["countryiso3code"]
        if r["value"] is None: continue
        cur = out.setdefault(c, {}).get(k)
        if cur is None or int(r["date"]) > cur[1]: out[c][k] = (r["value"], int(r["date"]))
    time.sleep(1)
json.dump(out, open("wb.json", "w"), indent=1)
for c in C: print(c, {k: (round(v[0], 1) if v[0] < 1e6 else f"{v[0]:.4g}", v[1]) for k, v in out.get(c, {}).items()})
