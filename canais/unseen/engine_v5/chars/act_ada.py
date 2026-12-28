# ada_acting.mp4: python3 act_ada.py sheet | python3 act_ada.py K N
from dm import *
from p2 import RI
import sys,os
JS=RI+"""
c.path([{t:0,x:-2.3,z:-1.1},{t:2.9,x:0,z:0},{t:3.5,x:0,z:0,yaw:.15},{t:10.62,x:0,z:0,yaw:.15},{t:11.15,x:-.05,z:-.30,yaw:.15,step:1}]);
c.pose('alert',{t:3.1,blend:.6}).pose('idle',{t:4.1,blend:.8}).pose('coverMouth',{t:5.1,blend:.7}).pose('hatInHands',{t:6.5,blend:.8}).pose('idle',{t:8.0,blend:.6}).pose('rifleHold',{t:8.9,blend:.55}).pose('aim',{t:9.55,blend:.6,shots:[10.6],target:[3.5,2.0,6],shake:.7}).pose('rifleHold',{t:12.1,blend:.7});
c.look([2.6,1.5,3.2],{t:1.3,blend:.5}).look(null,{t:2.2}).look([3.2,1.7,4.5],{t:3.0,blend:.4}).look([.30,1.15,2.2],{t:4.25,blend:.5}).look([.0,.55,1.0],{t:5.0,blend:.5}).look([.30,1.15,2.2],{t:6.3,blend:.55}).look([3.5,1.9,6],{t:8.6,blend:.35}).look([-.62,.12,.45],{t:12.3,blend:.5});
c.emotion('worried',.8,{t:1.2}).emotion('sad',.9,{t:4.3,blend:.7}).emotion('determined',1,{t:6.4,blend:.7}).emotion('afraid',.55,{t:8.6,blend:.3}).emotion('determined',1,{t:9.4,blend:.4}).emotion('afraid',.7,{t:10.6,blend:.08}).emotion('relieved',1,{t:11.7,blend:.8});
c.cry(.75,{t:4.2,blend:1}).cry(0,{t:8.0}).shiver(.5,{t:0}).shiver(0,{t:6});
const w=(t,l,d=.105)=>c.speak(l.map((v,i)=>({t:i*d,viseme:v[0],weight:v[1]??1})),{t0:t});
w(4.45,[['A',.8],['S',.6],['EH',.9],['D',.6],['X']]);w(4.95,[['X']]);w(6.35,[['A',.9],['M',1],['A',.6],['S',.6],['T',.7],['S',.6],['T',.6],['EH',1],['AA',.8],['L',.9],['A',.9],['V',1],['X']]);w(7.85,[['A',1],['W',.8],['L',.8],['L',.7],['I',1],['V',1],['X']],.115);
await window.setup('vic',"c.place(-.62,.42,.5).pose('sit',{t:-5}).pose('alert',{t:3.0,blend:.4}).pose('sit',{t:4.6,blend:.7}).pose('flat',{t:8.7,blend:.3}).pose('startle',{t:10.60,blend:.16}).pose('alert',{t:11.7,blend:.6}).pose('sit',{t:12.6,blend:.7}).look([2,1,4],{t:2.7,blend:.2}).look([0,1.0,0],{t:4.8}).look([3,1,5],{t:8.5,blend:.2}).look([0,1.0,-.2],{t:11.9}).earYaw(.6,{t:2.5,blend:.1}).earYaw(0,{t:3.4})",0);
window.pre=t=>c.hood(t<4.2);
"""
CAM="(()=>{const e=(a,b)=>{let u=Math.min(1,Math.max(0,(t-a)/(b-a)));return u*u*(3-2*u)};if(t<4.2){const r=C.ada_island._root(t),p=e(0,3.4);return [[r.x*.6+.7,.95,3.5-p*.7],[r.x*.85,.66,0]]}if(t<8.55){const p=e(4.2,8.4);return [[.36-.06*p,1.13,1.36-.24*p],[.02,1.075,.02]]}const p=e(10.55,10.75)*(1-e(10.8,11.5)),q=e(11.8,13.2);return [[-1.25+.2*q,.85+.01*p,2.95+.1*q],[.02-.12*q,.62-.04*q+.012*p,.15]]})()"
if sys.argv[1]=='sheet':
    with Stage() as s:
        s.setup('ada_island',JS);I=[];L=[]
        for t in[.4,1.,1.7,2.4,3.1,3.9,4.5,4.65,5.2,5.9,6.45,6.9,7.4,7.95,8.3,8.7,9.2,9.7,10.3,10.63,10.72,10.95,11.5,12.2,12.8,13.4]:I.append(s.shot(t,480,270,CAM,None,30));L.append(str(t))
        sheet(I,4,S+'aa.png',L)
else:
    k,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('fr',exist_ok=True)
    with Stage() as s:
        s.setup('ada_island',JS)
        for i in range(k,328,n):
            f=f'fr/{i:04d}.jpg'
            if not os.path.exists(f):s.shot(i/24,1920,1080,CAM,None,30,q=.95).save(f,quality=95)
