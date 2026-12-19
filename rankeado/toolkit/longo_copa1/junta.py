import pandas as pd, io, re, json, warnings; warnings.filterwarnings("ignore")
N = {"BRA":"Brazil","ARG":"Argentina","URY":"Uruguay","CHL":"Chile","COL":"Colombia","MEX":"Mexico","USA":"United States","CAN":"Canada","PRT":"Portugal",
"ESP":"Spain","FRA":"France","ITA":"Italy","DEU":"Germany","GBR":"United Kingdom","NLD":"Netherlands","BEL":"Belgium","HRV":"Croatia","CHE":"Switzerland",
"NOR":"Norway","RUS":"Russia","TUR":"Turkey","EGY":"Egypt","MAR":"Morocco","NGA":"Nigeria","ZAF":"South Africa","SAU":"Saudi Arabia","IND":"India",
"CHN":"China","JPN":"Japan","KOR":"South Korea","AUS":"Australia","JAM":"Jamaica"}
ALT = {"TUR":["Türkiye","Turkey"],"NLD":["Kingdom of the Netherlands","Netherlands"],"USA":["United States of America","United States"],"KOR":["Korea, South","Republic of Korea"],"RUS":["Russian Federation"],"GBR":["Great Britain"]}
def num(x):
    s = re.sub(r"\[.*?\]", "", str(x)).replace(",", "").replace("\u2212","-")
    m = re.search(r"-?\d+(\.\d+)?", s); return float(m.group()) if m else None
def clean(x): return re.sub(r"\[.*?\]|\(.*?\)|\*", "", str(x)).replace("\xa0"," ").strip()
def look(t, col, valcol):
    d = {}
    for _, r in t.iterrows():
        nm = clean(r[col])
        for c, n in N.items():
            if nm == n or nm in ALT.get(c, []) or nm.startswith(n + " ") and c in ("CHN","USA","FRA","NLD","GBR","DEU","DNK"):
                if c not in d: d[c] = (num(r[valcol]), nm)
    return d
R = lambda k: pd.read_html(io.StringIO(open(f"wp/{k}.html").read()))
out = {c: {} for c in N}
t = R("pop")[0]; [out[c].__setitem__("pop_un23", v[0]) for c, v in look(t, t.columns[0], t.columns[2]).items()]
t = R("area")[1]; [out[c].__setitem__("area_wp", v[0]) for c, v in look(t, t.columns[1], t.columns[2]).items()]
t = R("pib")[2]; [out[c].__setitem__("pib_imf26", v[0]) for c, v in look(t, t.columns[0], t.columns[1]).items()]
t = R("pibpc")[1]; [out[c].__setitem__("pibpc_imf26", v[0]) for c, v in look(t, t.columns[0], t.columns[1]).items()]
t = R("vida")[3]; [out[c].__setitem__("vida_wp24", v[0]) for c, v in look(t, t.columns[0], t.columns[1]).items()]
t = R("ouro")[1]; t.columns = ["_".join(map(str, x)) for x in t.columns]
cols = list(t.columns); print(cols[:16])
for _, r in t.iterrows():
    nm = clean(r[cols[0]])
    for c, n in N.items():
        if nm == n or nm in ALT.get(c, []):
            out[c]["ouro_wp"] = (num(r[cols[2]]), num(r[cols[7]]), num(r[cols[12]]) if len(cols) > 12 else None); out[c]["ouro_nome"] = nm
t = R("alto")[0]; [out[c].__setitem__("alto_wp", (v[0], v[1])) for c, v in look(t, t.columns[0], t.columns[2]).items()]
for _, r in t.iterrows():
    nm = clean(r[t.columns[0]])
    for c, n in N.items():
        if (nm == n or nm in ALT.get(c, [])) and "alto_nome" not in out[c]: out[c]["alto_nome"] = clean(r[t.columns[1]])
json.dump(out, open("wp.json","w"), indent=1, ensure_ascii=False)
for c in N: print(c, out[c])
