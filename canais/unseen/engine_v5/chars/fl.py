"""face sheet: python3 fl.py out.jpg id[,id] ["js per character"]  -> front, 3/4, profile, cool night light, per id"""
from dm import *
import sys
H="(()=>{const h=C['%s'].J,m=(h.eyeL.y+h.head.y)/2,a=%f,d=%f;return [[Math.sin(a)*d,m+%f,Math.cos(a)*d],[0,m+%f,.02]]})()"
def face(s,k,a,w=560,h=700,up=.02,fov=14.5,d=1.95,tu=.02,**o):return s.shot(1.55,w,h,H%(k,a,d,up,tu),None,fov,ext=.9,**{'noao':1,**o})
if __name__=='__main__':
    with Stage() as s:
        I=[]
        for k in sys.argv[2].split(','):
            s.setup(k,sys.argv[3] if len(sys.argv)>3 else '');I+=[face(s,k,0),face(s,k,.6),face(s,k,1.5),face(s,k,-.45,key=[-2.6,1.6,.9])]
        sheet(I,4,sys.argv[1])
