from dm import *
import sys
def faces(s,k,out,W=1.,n=640,js='',L=['neutral','worried','sad','afraid','angry','determined','relieved','happy']):
    I=[]
    for e in L:
        s.setup(k,f"c.look([.35,1.25,2.2]).setEmotion('{e}',{W});{js}");I.append(s.shot(1.6,n,n,f"(()=>{{const h=C['{k}'].J;return [[.40,h.eyeL.y+.03,1.75],[0,h.eyeL.y-.012,.02]]}})()",None,11.5,ext=.9,noao=1,q=.95))
    sheet(I,4,out,L)
if __name__=='__main__':
    with Stage() as s:
        for k in sys.argv[1].split(','):faces(s,k,S+f'e_{k}.png',float(sys.argv[2]) if len(sys.argv)>2 else 1.)
