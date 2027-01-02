# contorno real de cada município (malha do IBGE) -> rig do boneco
import json, subprocess, os, math, time
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely.ops import polylabel
R=json.load(open("d/cem.json")); os.makedirs("d/geo",exist_ok=True); G={}
for i,r in R.items():
    f=f"d/geo/{i}.json"
    if not os.path.exists(f) or os.path.getsize(f)<200:
        for k in range(4):
            subprocess.run(["curl","-s","--compressed","-m","60","-o",f,f"https://servicodados.ibge.gov.br/api/v3/malhas/municipios/{i}?formato=application/vnd.geo+json&qualidade=intermediaria"])
            try: json.load(open(f))["features"]; break
            except Exception: time.sleep(2)
    g=shape(json.load(open(f))["features"][0]["geometry"]); 
    if isinstance(g,MultiPolygon): g=max(g.geoms,key=lambda p:p.area)
    k=math.cos(math.radians(r["lat"])); P=Polygon([(x*k,-y) for x,y in g.exterior.coords]); s=1/math.sqrt(P.area)
    P=Polygon([(x*s,y*s) for x,y in P.exterior.coords])
    # arredonda um pouco: corpo de boneco, mas com o recorte reconhecível
    Q=P.simplify(.012).buffer(.045,join_style=1).buffer(-.06,join_style=1).buffer(.03,join_style=1)
    if isinstance(Q,MultiPolygon): Q=max(Q.geoms,key=lambda p:p.area)
    Q=Q.simplify(.004); c=polylabel(Q,.005); d=c.distance(Q.exterior); x0,y0,x1,y1=Q.bounds; cx=Q.centroid.x
    G[r["nome"]]=dict(pts=[(round(x-cx,4),round(y-y1,4)) for x,y in Q.exterior.coords],face=(round(c.x-cx,4),round(c.y-y1,4),round(d,4)),b=[round(v,4) for v in (x0-cx,y0-y1,x1-cx,0)],esc=s)
json.dump(G,open("geo.json","w"),ensure_ascii=False); print(len(G), sorted([(g["face"][2],n) for n,g in G.items()])[:12])
