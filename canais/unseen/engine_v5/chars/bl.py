"""body sheet: python3 bl.py out.jpg id[,id] ["js"]  -> front, 3/4 back, side, chest close"""
from dm import *
import sys
if __name__=='__main__':
    js=sys.argv[3] if len(sys.argv)>3 else ''
    with Stage() as s:
        I=[]
        for k in sys.argv[2].split(','):
            s.setup(k,js);n=dict(noao=1)
            I+=[s.shot(1.55,500,900,p,[0,.92,0],21,**n) for p in([0,1.2,5.4],[-3.6,1.4,-4.],[5.2,1.2,.9])]+[s.shot(1.55,700,900,[.5,1.55,2.6],[0,1.28,0],20,**n)]
        W=sum(i.size[0] for i in I[:4]);c=Image.new('RGB',(W,900*(len(I)//4)))
        for i,m in enumerate(I):c.paste(m,(500*(i%4),900*(i//4)))
        c.save(sys.argv[1],quality=90)
