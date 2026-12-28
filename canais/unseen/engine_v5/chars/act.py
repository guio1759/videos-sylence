# acting_test: python3 act.py sheet | python3 act.py K N (renders frames K::N)
from dm import *
import sys,os
JS="""
c.path([{t:.1,x:-2.75,z:-.75},{t:3.0,x:0,z:0},{t:3.75,x:0,z:0,yaw:.18}]);
c.pose('alert',{t:3.5,blend:.7}).pose('idle',{t:4.6,blend:.9}).pose('plead',{t:5.55,blend:.75}).pose('idle',{t:7.3,blend:.9}).pose('recoil',{t:8.75,blend:.42}).pose('alert',{t:10.05,blend:.9}).pose('point',{t:10.9,blend:.62,target:[3.2,1.75,2.2],side:'L'});
c.look([3.2,1.9,2.4],{t:2.75,blend:.55}).look([.55,1.42,4],{t:4.55,blend:.5}).look([.1,.9,1.6],{t:7.35,blend:.6}).look([3.2,1.9,2.2],{t:8.62,blend:.30}).look([.55,1.42,4],{t:10.75,blend:.5}).look([3.2,1.9,2.2],{t:11.9,blend:.45});
c.emotion('worried',.9,{t:2.95,blend:.5}).emotion('sad',.75,{t:6.9,blend:.7}).emotion('afraid',1,{t:8.68,blend:.24}).emotion('determined',1.1,{t:10.45,blend:.55});
const w=(t,l)=>c.speak(l.map((v,i)=>({t:i*.105,viseme:v[0],weight:v[1]??1})),{t0:t});
w(4.95,[['TH',.6],['A',.5],['L',.9],['AA',1],['EE',.6],['T',.6],['EE',.5],['S',.6],['X']]);   // The light is
w(5.95,[['AA',1.1],['O',.9],['T',.7],['X']]);                                                    // out.
w(6.55,[['EE',.6],['T',.7],['N',.6],['EH',.9],['V',1],['R',.6],['X']]);                          // It never
w(7.30,[['K',.6],['O',1.05],['Z',.6],['AA',1],['O',.8],['T',.7],['X']]);                         // goes out
w(8.80,[['AA',.8],['X']]);
w(11.0,[['K',.5],['EH',.9],['T',.8],['TH',.6],['A',.8],['B',1],['O',1.1],['T',.7],['X']]);      // Get the boat!
"""
CAM="(()=>{const m=(a,b,u)=>a+(b-a)*u,e=(a,b)=>{let u=Math.min(1,Math.max(0,(t-a)/(b-a)));return u*u*u*(u*(6*u-15)+10)},r=C.ducat._root(t),p=e(2.6,5.4),q=e(8.5,9.3),f=Math.min(1,Math.max(0,(t+.5)/3));const x=r.x*.55*(1-p),D=m(m(3.9,1.75,p),2.75,q),y=m(m(1.12,1.40,p),1.22,q);return [[x+.55,y+.04+.004*Math.sin(t*.9),D],[r.x*.8+m(0,.03,p)+q*.10,y-.02,0]]})()"
if sys.argv[1]=='sheet':
    with Stage() as s:
        s.setup('ducat',JS);I=[];L=[];T_=[.3,.8,1.3,1.8,2.3,2.8,3.3,3.8,4.5,5.05,5.35,5.7,6.05,6.4,6.85,7.4,7.8,8.5,8.8,8.95,9.2,9.7,10.3,10.8,11.1,11.35,11.7,12.4]
        for t in T_:I.append(s.shot(t,480,270,CAM,None,30));L.append(str(t))
        sheet(I,4,S+'act.png',L)
else:
    k,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('fr',exist_ok=True)
    with Stage() as s:
        s.setup('ducat',JS)
        for i in range(k,312,n):
            f=f'fr/{i:04d}.jpg'
            if not os.path.exists(f):s.shot(i/24,1920,1080,CAM,None,30,q=.95).save(f,quality=95)
