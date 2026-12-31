"""evidence stills of the Sundowner sets at 1080p -> evidence_l/y_*.jpg, with the cost of each picture. python3 yevidence.py [name ...]"""
import subprocess,sys,re
A=lambda k,i,a,x='':f"await add('{k}','{i}','S.ride(c);const a=S.anchors.{a};c.place(a[0],a[2],a[3]);{x}');"
W=lambda k,i,a,x='':f"await add('{k}','{i}','const a=S.worldAnchors.{a};c.place(a[0],a[2],a[3]);S.mount(c,a[1]);{x}');"
R=lambda *q:"return (async()=>{"+''.join(q)+"})()"
P="const cr=await makeCrowd(['soldier1','soldier3'],N_,{base:'../chars/out/',hat:i=>i%4!=2});S.rideCrowd(cr);for(const q of[0,.1])cr.update(1+q);".replace('N_','46')
E={
'evening':('evening:evening_beauty',''),
'tea':('evening:tea',R(A('b','brian','tea_b','c.setPose("sit",{seat:.44});c.look([0,1.2,-5.6])'),A('l','light40','tea_a','c.setPose("sit",{seat:.44});c.look([0,.9,-6.5])'))),
'grey':('grey:tea_wide',R("S.props.mugB.visible=false;",A('l','light40','tea_a','c.setPose("sit",{seat:.44});c.look(S.toWorld([0,.72,-7]));c.setEmotion("sad",.6)'))),
'mud':('mud:mud_wide',R(W('a','sylvia','mud_a','c.look([0,0,.4])'),W('b','light40','mud_b','c.look([2.7,.4,.5])'))),
'out':('channel_out:out_smoke',''),
'cruiser':('channel_out:cruiser',R(W('a','soldier1','cruiser2'),A('l','light40','rail_port','c.hat(true)'))),
'under_wall':('harbour:under_wall',R(W('o','wilde','officer','c.hat(true);c.look([1,1,-1])'))),
'wall_up':('harbour:wall_up',''),
'let_go':('harbour:let_go',"S.setLine(.55)"),
'packed':('channel_home:deck_above34',R(P)),
'packed_top':('channel_home:deck_above',R(P)),
'wheelhouse_plane':('channel_home:wheelhouse_plane',R("S.setAttack({T:1.15,turn:1});",A('r','roger','wheel','c.setPose("helm",{hub:1.06,r:.28});c.look([0,1.5,20]);c.setEmotion("afraid",.7)'),A('l','light40','beside_wheel','c.place(a[0],a[2],2.5);c.hat(true);c.look(t=>S.planePos(t))'))),
'dodge':('channel_home:dodge',"S.setAttack({T:-.1,turn:1})"),
'heel':('ramsgate:heel_rail',R("CAM={boat:1};S.setRoll(-30);",P)),
'ramsgate':('ramsgate:ramsgate_in',R(P)),
'quay':('quay:quay_wide',R(W('o','petty','quay_officer','c.hat&&c.hat(true)'),A('a','soldier1','hatch_out','c.hat(true)'))),
'cabin_empty':('cabin/filling:cutaway_wide',''),
'cabin_full':('cabin/full:cutaway',R("const cr=await makeCrowd(['soldier1','soldier3'],22,{base:'../chars/out/',hat:i=>i%4!=2});S.rideCrowd(cr);for(const q of[0,.1])cr.update(1+q);")),
'cabin_bath':('cabin/full:bath',R("const cr=await makeCrowd(['soldier1','soldier3'],22,{base:'../chars/out/',hat:i=>i%4!=2});S.rideCrowd(cr);for(const q of[0,.1])cr.update(1+q);")),
}
for n in sys.argv[1:] or E:
    h,js=E[n];q=subprocess.run(['python3','ysnap.py',f'evidence_l/y_{n}.jpg','1920','1080','1',f'{h}:{js}'],capture_output=True,text=True);m=re.search(r'(\d+) ms (\d+k) tris (\d+)',q.stdout);print(n,m.group(0) if m else q.stdout[-400:]+q.stderr[-400:],flush=True)
