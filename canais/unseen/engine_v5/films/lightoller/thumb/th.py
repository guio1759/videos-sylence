import sys,json;from lib import *
J=json.loads(sys.argv[1]);w,h=(2560,1440) if '-big' in sys.argv else (640,360)
P=Page('s98',w,h);I=[]
for id,t,o in J:
    P.ev('o=>{window.TH=o}',o);I.append(P.img(id,[t])[0])
P.close()
if w>640:[i.save(f'boards/TH_{k}.png') for k,i in enumerate(I)]
else:sheet(I,3,'boards/TH.jpg')
