import json, urllib.request, urllib.parse, time, sys
PAGES = {"pop": "List of countries and dependencies by population (United Nations)", "area": "List of countries and dependencies by area",
 "pib": "List of countries by GDP (nominal)", "pibpc": "List of countries by GDP (nominal) per capita", "vida": "List of countries by life expectancy",
 "ouro": "All-time Olympic Games medal table", "alto": "List of elevation extremes by country", "copa": "List of FIFA World Cup finals"}
for k, t in PAGES.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    u = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "parse", "page": t, "prop": "text", "format": "json", "redirects": 1})
    for tent in range(6):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "RankeadoBR/1.0 (video research)"}), timeout=90)); break
        except Exception as e: print("retry", k, e); time.sleep(60)
    open(f"wp/{k}.html", "w").write(d["parse"]["text"]["*"]); print(k, len(d["parse"]["text"]["*"])); time.sleep(3)
