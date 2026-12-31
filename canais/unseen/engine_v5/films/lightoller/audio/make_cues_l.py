"""First placement of every cue of the Lightoller film, computed from timeline.json (word times) -> cues.json. Run again after any change of the timeline.
After that the animation director moves "offset" by hand in cues.json (or here), always relative to a beat."""
import json,re
A='/home/claude/filme/audio/'; T=json.load(open(A+'timeline.json')); B={b['id']:b for b in T['beats']}; C=[]; M='/home/claude/musica/'
def w(b,word,n=0,end=False):
    q=[x for x in B[b]['speech']['words'] if re.sub("[^a-z]",'',x['w'].lower())==word]; return q[n]['t1' if end else 't0']-B[b]['t0']
def sp(b,end=True): return B[b]['speech']['t1' if end else 't0']-B[b]['t0']
def ln(b): return B[b]['t1']-B[b]['t0']
def add(ty,id,file,b,off,**k): C.append(dict(id=id,type=ty,file=file if file.startswith('/') else f'lib/{file}.wav',beat=b,offset=round(off,2),**k))
def fx(id,file,b,off,g,anchor,reason='',**k): add('fx',id,file,b,off,gain_db=g,anchor=anchor,reason=reason,**k)
def bed(id,file,b,off,tb,to,g,reason='',fi=.3,fo=.35,**k): add('bed',id,file,b,off,to_beat=tb,to_offset=round(to,2),gain_db=g,fade_in=fi,fade_out=fo,reason=reason,anchor='ambience, follows the cut',**k)
def mus(id,name,src,b,off,tb,to,g,fi,fo,reason): add('music',id,M+name+'.mp3',b,off,to_beat=tb,to_offset=round(to,2),src_in=src,gain_db=g,fade_in=fi,fade_out=fo,reason=reason,anchor='music, keep on phrase')
X=.12   # beds overlap a cut a little
# ================= 1 COLD OPEN
bed('a01_deep','deep_rumble','s01b01',0,'s01b04',X,-3,'inside the sea: weight',fi=.15,fo=.12); bed('a01_suck','shaft_suck','s01b01',0,'s01b04',X,-9,'water rushing past him into the shaft',fi=.15,fo=.12); bed('a01_bub','bubble_stream','s01b01',0,'s01b04',X,-14,'his air',fi=.1,fo=.12)
fx('f01_groan','steel_groan','s01b02',-.5,-15,'ship moves','the whole ship complains',space='memory',wet=-6); fx('f01_wire','wire_strain','s01b02',.55,-17,'he pushes with both arms','wire',lp=1400); fx('f01_wire2','wire_strain','s01b02',1.9,-19,'second push',lp=1100,pitch=.85)
bed('a01_eng','engine_run','s01b04',0,'s01b05',X,-10,'hard cut: 1940, diesel and wind',fi=.03,fo=.15); bed('a01_wake','wake','s01b04',0,'s01b05',X,-13,'wake',fi=.03,fo=.15)
bed('a01_both','water_lap','s01b05',0,'s01b05',ln('s01b05')-.6,-15,'only water: both boats',fo=1.2); fx('f01_roll','plank_creak2','s01b05',w('s01b05','if')-.75,-20,'hull heels in the match cut'); fx('f01_title','steel_groan','s01b05',sp('s01b05')+.15,-14,'black, small title','low steel under the title',lp=400)
mus('m01_deep','Deep_Haze',2.0,'s01b01',.0,'s02b01',.35,-13,.8,2.0,'one dark held theme: under water')
# ================= 2 BOAT DECK
bed('a02_air','air_sea','s02b01',-X,'s02b07',ln('s02b07')-.35,-17,'cold open air'); bed('a02_steam','steam_far','s02b01',-X,'s02b07',1.2,-19,'steam somewhere above'); bed('a02_voices','voices_deck','s02b01',-X,'s02b06',ln('s02b06'),-13,'distant people, no words',fo=2.5); bed('a02_lap','water_lap','s02b05',0,'s02b07',1.5,-17,'the sea is close now',fi=3)
fx('f02_fall','rope_pull','s02b02',w('s02b02','he')-.55,-17,'the boat starts down on its falls',space='deck'); fx('f02_block','steel_creak2','s02b02',w('s02b02','he')+.1,-19,'davit under load',space='deck'); fx('f02_boat','splash_mid','s02b02',sp('s02b02')+.05,-19,'keel meets the water',lp=1600,space='deck')
fx('f02_jump','boots_drop','s02b04',sp('s02b04')+.12,-10,'both feet back on deck',space='deck'); fx('f02_list','steel_groan','s02b05',.2,-19,'slope grows',lp=700)
fx('f02_push','sled_pass','s02b06',w('s02b06','they')-.2,-18,'Collapsible B slides on the roof',lp=1800,dur=2.4,fade_in=.3,fade_out=.4) ; fx('f02_push2','plank_creak2','s02b06',w('s02b06','push'),-16,'wood on wood'); fx('f02_slap','splash_big','s02b06',w('s02b06','down',0,True)+.12,-9,'it lands upside down',space='deck')
fx('f02_sea','heel_water','s02b07',.05,-13,'green water climbs the deck',fade_in=.5); fx('f02_breath','breath_in','s02b07',sp('s02b07')+.15,-14,'he breathes in'); fx('f02_dive','dive_under','s02b07',sp('s02b07')+.95,-6,'head goes under; the whole mix changes here')
mus('m02_nerves','Nerves',14.0,'s02b01',.3,'s02b07',sp('s02b07')+.98,-13,1.5,.06,'uneasy strings; cut dead by the dive')
# ================= 3 UNDER WATER, SURFACE, SINKING
D=sp('s02b07')+1.25
bed('a03_deep','deep_rumble','s02b07',D,'s03b07',.12,-3,'weight',fi=.25,fo=.08); bed('a03_bub','bubble_stream','s02b07',D,'s03b05',1,-12,'bubbles',fi=.2,fo=1); bed('a03_suck','shaft_suck','s03b02',.2,'s03b05',w('s03b05','lets')-.1,-7,'the ship breathes in; it stops with the air',fi=1.5,fo=.7)
fx('f03_slam','body_fall','s03b02',sp('s03b02')+.05,-9,'back hits the grating',lp=900); fx('f03_slamw','wire_strain','s03b02',sp('s03b02')+.09,-13,'wire takes his weight',lp=1800); fx('f03_bend','wire_strain','s03b03',sp('s03b03')+.05,-14,'the wire bends',lp=1500,pitch=.8); fx('f03_far','steel_groan','s03b03',.6,-18,'far down in the shaft',space='memory',lp=600)
fx('f03_blast','air_blast','s03b06',-1.55,-2,'peak (2.15 s into the file) = wall of bubbles hits him at s03b06 +0.6','the hinge of the scene'); 
bed('a03_night','air_sea','s03b07',.1,'s03b09',4.2,-20,'open night',fi=.08,fo=2.5); bed('a03_lap','water_lap','s03b07',.1,'s03b10',ln('s03b10'),-13,'small water round the hull',fi=.08); fx('f03_up','surface_break','s03b07',.05,-7,'he breaks the surface'); fx('f03_gasp','gasp','s03b07',.3,-9,'first air'); fx('f03_hand','slap_wet','s03b07',sp('s03b07')+.12,-10,'hand on wet planks')
fx('f03_ship','steel_groan','s03b07',.9,-15,'the ship behind him',space='memory'); fx('f03_funnel','funnel_fall','s03b08',w('s03b08','it')-2.45,-5,'water impact (2.55 s into the file) just as he says "It misses"',space='sea'); fx('f03_wave','heel_water','s03b08',w('s03b08','wave')-.6,-11,'the wave lifts hull and men')
fx('f03_down','ship_down','s03b09',-.2,-7,'lights out, the stern slides down',space='memory',wet=-4); fx('f03_creak','steel_creak2','s03b09',.5,-15,'last steel',space='memory',lp=900)
mus('m03_deep','Deep_Haze',48,'s03b01',.2,'s03b06',.15,-14,1.0,.5,'under-water theme again; the air blast takes its place, then no music at all')
# ================= 4 STARLIGHT: no music
bed('a04_lap','water_lap','s04b01',-X,'s04b13',.5,-17,'dead calm: small laps on planks',fi=.15,fo=1.5); bed('a04_air','air_sea','s04b01',-X,'s04b13',.5,-31,'almost nothing',fi=1,fo=1)
fx('f04_foot','slap_wet','s04b01',w('s04b01','wet'),-24,'water over the soles',lp=1500); fx('f04_step','step_wood2','s04b02',sp('s04b02')-.3,-22,'he climbs to the front',lp=1600); fx('f04_swell','swell_pass','s04b06',sp('s04b06')-.7,-17,'the swell arrives; he feels it first',lp=700)
fx('f04_up','bodies_down','s04b07',w('s04b07','up')+.25,-24,'thirty men get up, slowly',lp=700)
for k,(b,f) in enumerate([('s04b08','plank_creak2'),('s04b09','plank_creak'),('s04b10','plank_creak2')]): fx(f'f04_lean{k+1}',f,b,sp(b)+.15,-17,'bodies move together',lp=1600); fx(f'f04_lap{k+1}','swell_pass',b,sp(b)+.35,-21,'water runs along the edge',lp=1000)
fx('f04_out','breath_out','s04b10',sp('s04b10')+1.05,-17,'it works; he breathes out'); fx('f04_leana','plank_creak2','s04b11',w('s04b11','in')-.6,-22,'the lean repeats like breathing',lp=1300); fx('f04_leanb','plank_creak','s04b11',sp('s04b11')-.1,-23,'and again',lp=1300)
fx('f04_gap','step_wood3','s04b12',w('s04b12','close')-.1,-19,'a man steps into the empty place',lp=1500); fx('f04_leanc','plank_creak2','s04b12',sp('s04b12')+.1,-21,'they keep leaning',lp=1300)
bed('a04_dawn','air_sea','s04b13',.2,'s04b16',ln('s04b16'),-23,'first wind of the morning',fi=2,fo=.8); bed('a04_dlap','water_lap','s04b13',0,'s04b16',ln('s04b16'),-14,'sea wakes',fi=1.5,fo=.8)
fx('f04_whistle','officer_whistle','s04b14',.35,-9,'he blows: three calls',space='sea'); fx('f04_echo','officer_whistle','s04b14',.8,-27,'comes back off the water',lp=3600,space='arctic'); fx('f04_oars','water_slosh','s04b16',.2,-17,'lifeboat alongside'); fx('f04_off','step_wood5','s04b16',sp('s04b16')+.2,-16,'he steps across')
# ================= 5 DESK
fx('f05_photo','newsprint2','s05b01',.15,-19,'photo of Lightoller slides in'); fx('f05_photo2','page_smooth','s05b01',w('s05b01','lightoller')-.35,-20,'Titanic photo'); bed('a05_room','voices_quay','s05b02',-.05,'s05b03',ln('s05b03'),-23,'hearing room: people sitting still',lp=900)
fx('f05_medal','bead_tin','s05b04',w('s05b04','two')+.05,-21,'first medal on the wood'); fx('f05_medal2','bead_tin','s05b04',w('s05b04','medals',0,True)+.05,-18,'second medal',pitch=1.08); fx('f05_env','paper_fold','s05b04',w('s05b04','company')-.1,-18,'White Star envelope')
bed('a05_mud','shore_birds','s05b05',-X,'s05b06',.3,-19,'mud creek'); bed('a05_wind','wind_thin','s05b05',-X,'s05b06',.3,-24,'reeds'); fx('f05_knock','step_wood1','s05b05',w('s05b05','one',0,True)+.05,-12,'Sylvia knocks on the hull'); fx('f05_knock2','step_wood1','s05b05',w('s05b05','one',0,True)+.24,-13,'second knock')
bed('a05_eve','water_lap','s05b06',0,'s06b05',.1,-16,'evening mooring',fi=.4); bed('a05_gull','gulls','s05b06',.2,'s06b02',0,-27,'far gulls',fi=1,fo=1.5); fx('f05_hal','halyard1','s05b06',sp('s05b06')+.05,-22,'rigging, first evening afloat')
mus('m04_carpe','Carpe_Diem',8,'s05b04',.0,'s06b04',ln('s06b04')-.1,-15,1.0,.9,'light, dry: the good years; it ends with the tap on the mug')
bed('a05_tone','room_tone','s05b01',-X,'s05b05',.3,-22,'quiet room under the desk',fi=.2,fo=.4)
# ================= 6 HOME
fx('f06_mugs','cups_clink','s06b01',.25,-19,'tea on deck'); fx('f06_dive','cloth_grab','s06b02',w('s06b02','nose')-.1,-24,'sleeve: hand tips up'); fx('f06_tap','spoon_bowl','s06b04',sp('s06b04')+.12,-15,'he taps the mug aside')
bed('a06_grey','wind_thin','s06b05',0,'s06b05',ln('s06b05'),-20,'same place, the light has gone',fi=.8,fo=.12); bed('a06_glap','water_lap','s06b05',0,'s06b05',ln('s06b05'),-20,'',fi=.3,fo=.12); fx('f06_mug','book_thump','s06b05',sp('s06b05')+.5,-20,'he sets the second mug down where it was',lp=1400)
fx('f06_ring','telephone_one','s06b06',.0,-10,'telephone in the hall',space='room'); fx('f06_ring2','telephone_one','s06b06',w('s06b06','rings',0,True)+.03,-19,'second ring, cut when he lifts it',dur=.75,fade_out=.03,space='room')
k=0; t=.6
while t<ln('s06b06')+ln('s06b07')-.2:
    b,o=('s06b06',t) if t<ln('s06b06') else ('s06b07',t-ln('s06b06')); fx(f'f06_tick{k}','clock_tick',b,o,-27,'hall clock',space='room'); t+=1.0;k+=1
fx('f06_down','trap_click','s06b07',sp('s06b07')+.3,-15,'he hangs up',lp=2500)
bed('a06_tone','room_tone','s06b06',-.1,'s07b01',.12,-22,'the hall at home',fi=.12,fo=.2,src_in=11)
# ================= 7 OUT
bed('a07_eng','engine_run','s07b01',-X,'s07b04',.3,-11,'Sundowner at ten knots',fo=.8); bed('a07_wake','wake','s07b01',-X,'s07b04',.3,-15,'wake',fo=.8); bed('a07_gull','gulls','s07b01',.1,'s07b02',1,-25,'last gulls',fo=1.5)
fx('f07_rope','rope_pull','s07b01',w('s07b01','sea'),-20,'Gerald coils a rope badly'); fx('f07_match','match','s07b03',sp('s07b03')+.05,-15,'match for the pipe')
bed('a07_fire','fire_boat','s07b04',0,'s07b05',1.8,-9,'burning motor boat',fi=.5,fo=1.6); bed('a07_idle','engine_idle','s07b04',.2,'s07b06',.1,-13,'throttled back',fi=.8); bed('a07_lap','water_lap','s07b04',.2,'s07b06',.1,-16,'hull to hull'); fx('f07_step','boots_drop','s07b04',w('s07b04','five')-.1,-15,'a man lands on the deck'); fx('f07_step2','step_wood4','s07b04',sp('s07b04')+.05,-15,'and another')
bed('a07_guns','guns_far','s07b05',w('s07b05','he')-.3,'s08b04',0,-10,'where the smoke is',fi=1.5,fo=.2,lp=320); bed('a07_harb','engine_idle','s07b06',0,'s08b01',.4,-13,'creeping in',lp=1200); bed('a07_smoke','fire_boat','s07b06',0,'s08b04',0,-22,'oil fires far off',lp=500); fx('f07_wreck','steel_creak2','s07b06',w('s07b06','continuous')-.8,-17,'wreck moves in the swell',space='steel')
mus('m05_moor','Moorland',4,'s07b01',.4,'s07b06',ln('s07b06')+.4,-14,1.5,1.8,'curious, then uneasy')
# ================= 8 ALONGSIDE
bed('a08_hum','destroyer_hum','s08b01',-X,'s08b04',.05,-15,'grey steel wall, fans running',fo=.15); bed('a08_lap','water_lap','s08b01',-X,'s08b04',.05,-12,'water between two hulls',fo=.15); bed('a08_men','voices_quay','s08b01',-X,'s08b04',.05,-18,'soldiers above',fo=.15)
fx('f08_land1','boots_drop','s08b04',.02,-15,'first boots',space='cabin'); fx('f08_land2','bodies_down','s08b04',w('s08b04','bunks',0,True)+.02,-17,'on the bunks',space='cabin'); fx('f08_land3','boots_drop','s08b04',w('s08b04','floor',0,True)+.02,-17,'on the floor',space='cabin'); fx('f08_bath','helmet_knock','s08b04',w('s08b04','bath',0,True)+.04,-12,'helmet on the bathtub',space='cabin')
bed('a08_cab','engine_below','s08b04',0,'s08b07',.05,-10,'engine through the bulkhead',fo=.15); bed('a08_cmen','voices_cabin','s08b04',0,'s08b07',.05,-13,'men breathing and muttering',fo=.15)
bed('a08_hum2','destroyer_hum','s08b07',0,'s08b10',ln('s08b10')-.4,-16,'back in the shadow of the wall',fo=2); bed('a08_lap2','water_lap','s08b07',0,'s08b10',ln('s08b10'),-12,'water'); bed('a08_guns2','guns_far','s08b07',0,'s08b10',ln('s08b10'),-10,'guns',src_in=14,lp=320); bed('a08_men2','voices_quay','s08b07',0,'s08b08',.3,-17,'they settle; his order stops the talk',fo=.5)
fx('f08_step','step_wood6','s08b07',w('s08b07','so'),-17,'Gerald steps between them'); fx('f08_roll','plank_creak2','s08b09',w('s08b09','longer')-.5,-15,'she rolls, and waits'); fx('f08_1912','plank_creak2','s08b09',sp('s08b09')+.05,-17,'flash of 1912: the same creak',space='memory',lp=1600)
fx('f08_rope','rope_pull','s08b10',w('s08b10','lets')-.1,-14,'the rope runs out'); fx('f08_ropew','splash_puddle','s08b10',sp('s08b10')+.1,-13,'and drops in the water'); bed('a08_go','engine_run','s08b10',sp('s08b10')-.2,'s09b01',.1,-11,'ahead',fi=1.2)
mus('m06_moor','Moorland',96,'s08b07',.2,'s08b10',ln('s08b10')+.3,-16,2.0,1.2,'same theme, lower: weight')
# ================= 9 THE PLANE: no music until it is over
bed('a09_eng','engine_run','s09b01',0,'s09b06',.2,-11,'engine',fi=.1,fo=1.2); bed('a09_wake','wake','s09b01',0,'s09b06',.2,-14,'wake',fi=.1,fo=1.2); bed('a09_hold','engine_run','s09b06',0,'s09b07',.25,-20,'the world narrows while he waits',lp=260,fi=.8,fo=.05)
fx('f09_dot','plane_far','s09b01',.0,-15,'a dot in the sun'); d=-4.0; fx('f09_pass','plane_pass','s09b08',1.5-5.6,-3,'closest point (5.6 s into the file) = over the wheelhouse at s09b08 +1.5')
fx('f09_wheel','wheel_spin','s09b07',sp('s09b07')-.12,-11,'Roger spins the wheel',space='wheelhouse'); fx('f09_mg','mg_burst','s09b08',.28,-7,'he fires',space='out'); fx('f09_line','bullets_water','s09b08',.40,-6,'white line of water exactly where she was'); fx('f09_heel','heel_water','s09b08',.15,-10,'she heels'); fx('f09_creak','plank_creak','s09b08',.5,-13,'frames take the load')
bed('a09_flat','engine_flat','s09b07',sp('s09b07'),'s09b11',.6,-10,'flat out',fi=.3,fo=1.5); bed('a09_wake2','wake','s09b07',sp('s09b07'),'s09b11',.6,-12,'hard turn',fi=.3,fo=1.5)
P2=sp('s09b10')+1.25; fx('f09_pass2','plane_pass2','s09b10',P2-4.4,-4,'second pass: closest point 4.4 s into the file'); fx('f09_wheel2','wheel_spin','s09b10',sp('s09b10')-.1,-12,'wheel the other way',space='wheelhouse'); fx('f09_mg2','mg_burst','s09b10',sp('s09b10')+.28,-8,'second burst',space='out',pitch=1.04); fx('f09_line2','bullets_water','s09b10',sp('s09b10')+.40,-7,'second white line'); fx('f09_heel2','heel_water','s09b10',sp('s09b10')+.1,-11,'heels to the other side')
fx('f09_away','plane_away','s09b11',sp('s09b11')-1.2,-13,'he gives up and shrinks'); fx('f09_laugh','men_chuckle','s09b11',sp('s09b11')+.35,-20,'somebody laughs, half crying',lp=3000); bed('a09_home','engine_run','s09b11',.4,'s10b03',.4,-14,'the engine is still there',fi=1.5,fo=.7); bed('a09_wake3','wake','s09b11',.4,'s10b03',.4,-17,'wake',fi=1.5,fo=.7)
fx('f09_hand','cloth_grab','s09b13',sp('s09b13')+.35,-21,'flat hand on the wheelhouse roof',lp=1200)
mus('m07_hope','Eternal_Hope',0,'s09b12',.1,'s10b02',.25,1,1.5,.7,'the emotional theme, first time: after the fighter; it stops when they stand up')
# ================= 10 THE DANGER IS JOY
bed('a10_gull','gulls','s10b01',.3,'s10b03',.3,-24,'land',fi=1.5,fo=.5); fx('f10_cheer','men_cheer','s10b02',sp('s10b02')-.05,-8,'they see home and get up',space='out')
fx('f10_mugs','cups_clink','s10b03',.75,-13,'mugs slide'); fx('f10_mugs2','cups_clink','s10b03',1.35,-15,'and go',pitch=.9); fx('f10_roll','plank_creak2','s10b03',.45,-8,'the same creak as 1912'); fx('f10_rail','heel_water','s10b03',.9,-7,'the rail goes under'); bed('a10_rail','wake','s10b03',.8,'s10b05',.05,-13,'water along the deck',fi=1,fo=.06)
fx('f10_over','steel_groan','s10b04',.2,-14,'she starts to go over',lp=700); bed('a10_1912','water_lap','s10b05',0,'s10b05',ln('s10b05'),-13,'1912: starlight, small laps',fi=.05,fo=.05); fx('f10_1912','plank_creak2','s10b05',.15,-19,'1912',space='memory',lp=1500)
bed('a10_rail2','wake','s10b06',0,'s10b07',1.0,-13,'back on the deck',fi=.04,fo=.9); fx('f10_down','bodies_down','s10b06',sp('s10b06')-.35,-8,'everybody drops'); fx('f10_down2','bodies_down','s10b07',.05,-9,'the last ones',pitch=.9); fx('f10_helm','helmet_knock','s10b07',.3,-16,'one helmet')
bed('a10_hang','water_lap','s10b07',.6,'s10b08',1.2,-13,'nobody breathes: only water along the rail',fi=.8,fo=1.5); fx('f10_hang','plank_creak2','s10b07',w('s10b07','hangs')+.25,-14,'she hangs there',pitch=.85)
fx('f10_back','swell_pass','s10b08',w('s10b08','comes')-.5,-12,'water lets go of the deck'); fx('f10_out','breath_out','s10b08',sp('s10b08')+.25,-13,'he breathes out exactly as in 1912'); bed('a10_eng','engine_idle','s10b08',.6,'s11b01',.3,-13,'the engine, still running',fi=2,fo=.6)
# ================= 11 QUAY
bed('a11_quay','harbour','s11b01',-X,'s11b04',.6,-17,'Ramsgate harbour',fo=1.5); bed('a11_men','voices_quay','s11b01',-X,'s11b03',1.2,-14,'men on the quay',fo=2); bed('a11_gull','gulls','s11b01',0,'s11b04',2,-24,'evening gulls',fo=2)
for k,(q,f) in enumerate([('ten','step_wood1'),('fifty','step_wood3'),('hundred','step_wood5'),('coming','step_wood2')]): fx(f'f11_step{k}',f,'s11b01',w('s11b01',q)+.12,-14,'boots on the gangway'); fx(f'f11_stepb{k}',f'step_wood{(k*2)%6+1}','s11b01',w('s11b01',q)+.42,-17,'and more')
fx('f11_rope','rope_pull','s11b03',w('s11b03','he')-.2,-16,'he is already coiling the rope'); bed('a11_lap','water_lap','s11b04',0,'s11b06',.1,-16,'empty deck',fi=1.2); fx('f11_1912','plank_creak2','s11b05',w('s11b05','boat')-.2,-19,'dissolve to 1912',space='memory',lp=1600)
fx('f11_photo','newsprint2','s11b06',.1,-19,'real photograph'); fx('f11_photo2','page_smooth','s11b06',w('s11b06','sundowner')-.4,-20,'Sundowner today')
bed('a11_deck','engine_run','s11b07',0,'s11b07',sp('s11b07')+1.6,-17,'back on the deck',fi=.6,fo=1.4,lp=900); bed('a11_wake','wake','s11b07',0,'s11b07',sp('s11b07')+1.6,-17,'',fi=.6,fo=1.4)
E0=B['s11b04']['t0']+.2; END=T['total']-E0
mus('m08_hope','Eternal_Hope',round(282.0-END,2),'s11b04',.2,'s11b07',ln('s11b07'),-10,1.8,.4,'the emotional theme to its own real ending, on the end card')
json.dump({'_how':'offset = seconds from the start of beat; edit here or in make_cues_l.py, then python3 mix.py','cues':C},open(A+'cues.json','w'),indent=1,ensure_ascii=False)
import os
miss={c['file'] for c in C if not os.path.exists(c['file'] if c['file'].startswith('/') else A+c['file'])}; print(len(C),'cues; missing files:',miss or 'none'); assert len({c['id'] for c in C})==len(C)
