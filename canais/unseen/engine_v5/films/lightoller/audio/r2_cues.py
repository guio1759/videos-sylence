"""Round 2 cue edits, once, from backup_r1/cues.json. Afterwards edit cues.json by hand."""
import json,sys
A='/home/claude/filme/audio/'; J=json.load(open(A+'backup_r1/cues.json')); C={c['id']:c for c in J['cues']}; T={b['id']:b for b in json.load(open(A+'timeline.json'))['beats']}
def w(b,x,n=0,e=1): q=[k for k in T[b]['speech']['words'] if k['w'].lower()==x][n]; return q['t1' if e else 't0']
def at(i,b,t,**k): c=C[i]; c.pop('t',None); c['beat']=b; c['offset']=round(t-T[b]['t0'],3); c.update(k)
def add(i,f,b,t,g,anchor,reason,**k): c=dict(id=i,type='fx',file=f'lib/{f}.wav',beat=b,offset=round(t-T[b]['t0'],3),gain_db=g,anchor=anchor,reason=reason,**k); C[i]=c; J['cues'].append(c)
# s01: silence with something breathing in it
add('f01_snuffle0','bear_snuffle2','s01b01',3.62,-15,'the shadow on the canvas, cat already awake','we hear what the narrator has just named',dur=1.0,fade_out=.35,lp=1200,pan=.4,space='tent')
add('f01_inh','breath_in','s01b01',4.62,-20,'her eyes open: she breathes in and holds it (breath held 5.1-7.0)','then nothing from her',dur=.55,fade_out=.12,pitch=1.05)
add('f01_brush','canvas_flap4','s01b01',7.05,-15,'the big shadow passes over the canvas: fur brushes the cloth','it is touching the tent',fade_in=.1,fade_out=.25,pan=.1,lp=2500)
add('f01_snuffle3','bear_snuffle','s01b01',8.55,-11,'shadow over her; her hand has the rifle','closest breath, right before the flap',dur=1.1,fade_in=.08,fade_out=.4,pan=.05)
# s06
at('f06_pen','s06b04',T['s06b04']['t0']-.05,dur=1.05); at('f06_pen2','s06b05',T['s06b05']['t0']-.45); C['f06_paper']['offset']=1.64
C['m06_low'].update(to_beat='s06b06',to_offset=round(w('s06b06','alive')+1.0-T['s06b06']['t0'],2)); at('f06_settle','s06b06',w('s06b06','alive')+.45); at('f06_grip','s06b06',270.49)
E0,E1=253.9,257.3
def bed(i,f,g,src,**k): t=T['s06b04']['t0']; c=dict(id=i,type='bed',file=f'lib/{f}.wav',beat='s06b04',offset=round(E0-t,3),to_beat='s06b04',to_offset=round(E1-t,3),gain_db=g,src_in=src,fade_in=.04,fade_out=.06,anchor='EXTERIOR SHOT 253.9-257.3: move both ends with the cuts',reason='hauling wood in the wind',requires='exterior: Ada drags driftwood in the wind',**k); C[i]=c; J['cues'].append(c)
bed('a06_ext_wind','wind_out',-9,33); bed('a06_ext_gust','gale',-13,17)
for k,(t,f) in enumerate(((254.35,'step_snow5'),(255.10,'step_snow2'),(255.85,'step_snow7'),(256.60,'step_snow4'))): add(f'f06_haul{k}',f,'s06b04',t,-14,f'exterior: step {k+1} in the snow while she pulls','weight',requires='exterior shot, foot lands',lp=6000)
add('f06_drag','sled_runners','s06b04',254.6,-20,'log drags on the crust behind her','wood on snow',requires='exterior shot, dragged wood',dur=2.4,fade_in=.3,fade_out=.4,lp=3500) if __import__('os').path.exists(A+'lib/sled_runners.wav') else None
# s11
at('f11_nose','s11b01',w('s11b01','knight')+.02,dur=.5,fade_out=.1); f=w('s11b02','do'); at('f11_fold','s11b02',f+.18); at('f11_crease','s11b02',f+.72)
at('f11_letter','s11b03',T['s11b03']['t0']+.40); at('f11_bible','s11b03',w('s11b03','promise')+.10); C['m11_piano']['offset']=.2
at('f11_trap','s11b04',w('s11b04','again')+.05); at('f11_rifle','s11b04',w('s11b04','practiced')+.05); at('f11_thread','s11b04',w('s11b04','her')+.12)
# sounds that need a picture
R={'f05_press':'s05_18: her knuckles strike the snow crust above the trap (not her skirt), at 218.44','f06_put':'s06_09: the book visible beside his hand when it lands','f06_cup':'s06_09: the tin cup visible while she slides it','f07_splash':'s07_01: a puddle under her and a small splash at 272.73; no puddle -> set "off": true and raise nothing','f08_knot':'s08_09: insert or 3/4 view of the double knot being pulled tight at 332.04','f09_bead':'s09_18: a small tin beside her knee, bead falls in at 379.39'}
for i,r in R.items(): C[i]['requires']=r
J['_how']+=' ; "off": true silences a cue; "requires" = picture without which the sound must be switched off'
json.dump(J,open(A+'cues.json','w'),indent=1,ensure_ascii=False)
for i in ('f06_pen','f06_pen2','f06_paper','f06_settle','f06_grip','f11_nose','f11_fold','f11_crease','f11_letter','f11_bible','f11_trap','f11_rifle','f11_thread','f06_pick','f06_page','f06_put','f06_cup'): print(i,round(T[C[i]['beat']]['t0']+C[i]['offset'],2),end=' | ')
