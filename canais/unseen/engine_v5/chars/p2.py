from dm import *
import sys
RI="const M=(c)=>new T.MeshStandardMaterial({color:c,roughness:.6}),g=new T.Group(),a=(G,m,x,y,z)=>{const o=new T.Mesh(G,m);o.position.set(x,y,z);o.castShadow=true;g.add(o);return o};a(new T.BoxGeometry(.03,.05,.34),M(0x6b4428),0,-.03,-.16);a(new T.BoxGeometry(.03,.035,.40),M(0x6b4428),0,.005,.22);const b=a(new T.CylinderGeometry(.009,.009,.62,8),M(0x33363a),0,.028,.40);b.rotation.x=Math.PI/2;c.rifle(g);"
L=[('sew','sitGround',''),('sew','sitLog',''),('writeLap','sitGround',''),('type','heels','table:.42'),('tie','stand',''),('button','kneel','target:[0,.62,.42]'),('aim','stand',''),('aim','kneel','shots:[.93]'),('aim','crouch',''),('rifleLap','sitGround',''),('rifleHold','stand',''),
('sitGround','',''),('heels','',''),('kneel','',''),('kneelBoth','',''),('crouch','',''),('lieBack','','h:.3'),('lieBack','','h:.3,raise:1'),('lieSide','','h:.3'),('writeBed','','h:.3'),('haul','stand',''),('haulUp','stand',''),('haulShoulder','stand',''),('suitcase','stand',''),('dig','heels',''),('press','heels',''),('trace','heels',''),('chop','stand',''),('saw','stand',''),('stir','stand',''),('pour','heels',''),('raiseR','stand',''),('showL','stand',''),('cup','stand','up:1'),('toast','stand',''),('glasses','stand',''),('hole','stand',''),('coverMouth','stand',''),('wipeEyes','stand',''),('smoothHair','stand',''),('wave','stand','big:1'),('shrug','stand',''),('salute','stand',''),('hatInHands','stand',''),('holdPet','stand',''),('offer','kneelBoth',''),('feed','kneelBoth',''),('holdFace','kneel','target:[0,.75,.33]')]
if __name__=='__main__':k=sys.argv[1];out=sys.argv[2];sel=sys.argv[3].split(',') if len(sys.argv)>3 else None
if __name__=='__main__':
    with Stage() as s:
        I=[];B=[]
        for p,on,o in L:
            if sel and p not in sel:continue
            r=RI if p in('aim','rifleLap','rifleHold','chop','saw') else ''
            s.setup(k,r+f"c.setPose('{p}',{{{('on:%r,'%on) if on else ''}{o}}})")
            lie=p in('lieBack','lieSide','writeBed');I.append(s.shot(1.,300,340,[1.6,1.15,2.5] if not lie else [2.4,1.4,1.6],[0,.62,.12] if not lie else [0,.4,0],31));B.append(p+(' + '+on if on else ''))
        sheet(I,8,out,B)
