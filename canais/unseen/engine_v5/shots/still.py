#!/usr/bin/env python3
"""python3 still.py t [t ...]  full 1920x1080 stills at film times -> boards/still_<t>.jpg, with the time per picture (second draw, warm)"""
from lib import *
for sc in {next(b['id'][:3] for b in json.load(open(R+'audio/timeline.json'))['beats'] if b['t0']<=float(t)<b['t1']) for t in sys.argv[1:]}:
    P=Page(sc,1920,1080)
    for t in sys.argv[1:]:
        s=[s for s in P.shots if s['t0']<=float(t)<s['t1']]
        if s:
            P.raw(s[0]['id'],[float(t)]);a=time.time();b=P.raw(s[0]['id'],[float(t)],q=.95)[0];open(f'{S}boards/still_{t}.jpg','wb').write(b);print(s[0]['id'],t,f'{time.time()-a:.2f} s',P.ev('API.info()'))
    P.close()
