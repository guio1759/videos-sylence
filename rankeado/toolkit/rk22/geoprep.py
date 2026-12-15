import json, math
def rings(g):
    if g['type']=='Polygon': return [g['coordinates'][0]]
    return [p[0] for p in g['coordinates']]
def proj(rs, c=None):
    if c is None:
        pts=[p for r in rs for p in r]; c=(sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    k=math.cos(math.radians(c[1]))
    return [[(round((p[0]-c[0])*111.32*k,2), round(-(p[1]-c[1])*110.57,2)) for p in r] for r in rs], c
def area(rs):
    t=0
    for r in rs:
        s=0
        for i in range(len(r)): x1,y1=r[i];x2,y2=r[(i+1)%len(r)]; s+=x1*y2-x2*y1
        t+=abs(s)/2
    return t
out={"mun":{},"cty":{},"st":{},"br":[]}
M={}
for c in (13,15,35):
    for f in json.load(open(f'geo/m{c}.json'))['features']: M[f['properties']['name']]=f['geometry']
MUN=['Altamira','Barcelos','São Gabriel da Cachoeira','Oriximiná','Tapauá','São Félix do Xingu','Atalaia do Norte','Almeirim','Jutaí','Lábrea','São Paulo']
for n in MUN:
    rs=rings(M[n]); p,c=proj(rs); out["mun"][n]={"km":p,"ll":rs if n!='São Paulo' else [], "c":c}
TRUE={'Lithuania':65300,'Sri Lanka':65610,'Ireland':70273,'Panama':75417,'Austria':83871,'Czech Republic':78865,'Iceland':103000,'South Korea':100210,'North Korea':120538,'Greece':131990}
Wd={f['properties']['name']:f['geometry'] for f in json.load(open('geo/world.json'))['features']}
for n,a in TRUE.items():
    rs=rings(Wd[n])
    if n=='Greece':  # mantém só ilhas/partes maiores
        pass
    p,c=proj(rs); s=math.sqrt(a/area(p)); out["cty"][n]=[[(x*s,y*s) for x,y in r] for r in p]
B=json.load(open('br.geojson'))
for f in B['features']:
    sg=f['properties']['sigla']; rs=rings(f['geometry'])
    out["br"].append({"sigla":sg,"ll":rs})
    if sg in ('RJ','ES','AL','SE','DF'):
        p,c=proj(rs); out["st"][sg]=p
json.dump(out,open('geo.json','w'))
for sg,p in out["st"].items(): print(sg, round(area(p)))
