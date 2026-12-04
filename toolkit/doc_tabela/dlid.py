import json,sys,os,time,urllib.request
sys.path.insert(0,'/home/claude/videos-sylence/toolkit/common'); import fotos_cc
db=json.load(open('/tmp/ovdb.json')); LIC=fotos_cc.LIC
for arg in sys.argv[1:]:
    d,i=arg.split(':'); r=db[i]; p=f'/home/claude/doc/fotos/{d}'; os.makedirs(p,exist_ok=True)
    fn=f'{p}/cc_{i}.jpg'
    if not os.path.exists(fn):
        url=r['url']; w=max(r['width'] or 0,r['height'] or 0)
        if w>960 and '/wikipedia/commons/' in url and '/thumb/' not in url:
            pre,rest=url.split('/wikipedia/commons/',1); name=rest.split('/')[-1]; url=f'{pre}/wikipedia/commons/thumb/{rest}/960px-{name}'
        ok=False
        for k in range(4):
            try: data=fotos_cc._get(url,1); open(fn,'wb').write(data); ok=True; break
            except Exception as e: print('retry',i,e); time.sleep(30*(k+1))
        if not ok: continue
        time.sleep(8)
    cf=f'{p}/creditos.json'; c=json.load(open(cf)) if os.path.exists(cf) else {}
    lic=LIC.get(r['license'],r['license'].upper())+(' '+r['license_version'] if r.get('license_version') and r['license'] not in ('cc0','pdm') else '')
    c[os.path.basename(fn)]={'file':fn,'title':r['title'],'credit':f"Foto: {(r.get('creator') or 'autor desconhecido').strip()[:40]} / Wikimedia Commons, {lic}",'page':r.get('foreign_landing_url')}
    json.dump(c,open(cf,'w'),ensure_ascii=False,indent=1); print('ok',d,i,r['title'][:50])
