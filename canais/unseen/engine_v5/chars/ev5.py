# phase 5 sheets: python3 ev5.py hands contacts knight skirt
import sys,ct1,sk,hug,kn
from dh import *
from PIL import ImageDraw
E='/home/claude/filme/chars/evidence/'
def lab(L,I):
    for l,i in zip(L,I):d=ImageDraw.Draw(i);d.rectangle([0,0,12+7*len(l),18],fill=(0,0,0));d.text((6,3),l,fill=(255,235,160))
def out(n,names,L,cols,w,h,t=1.4):
    I=shots4(L,None,cols,w,h,t);lab(names,I);R=(len(I)+cols-1)//cols;o=Image.new('RGB',(cols*w,R*h))
    for i,m in enumerate(I):o.paste(m,(i%cols*w,i//cols*h))
    o.save(E+n+'.jpg',quality=90);print(n,o.size)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a=='contacts':
            k=['pencil','needle','hands','handle','bowl','book','crease','flap','can','pole','trap','height','shoulder','far2','near','sleeve','cap0','cap1','cap2','cap3'];out('contacts_v5',k,[ct1.X[x] for x in k],4,960,540,2.)
        if a=='knight':out('knight_v5',['strong','beard','indoor_beard','weak','dying']*2+['crawford_stubble','master','dying lieBack','dying lieBack','bennett toe'],kn.L,5,640,720)
        if a=='skirt':out('skirt_v5',['kneel','kneelBoth','kneelBoth side','heels','sit','sitGround','crouch','run','run','run','kneelBoth','kneel','sitLog','run','run','crouch','hug','hug','hug','hug',"hug face in","hug face in","hug mirrored"],sk.L+hug.L[:7],4,760,600)
