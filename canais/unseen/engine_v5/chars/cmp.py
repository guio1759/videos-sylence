# likeness check: photo | same angle grey | colour views | medium-shot size
from dm import *
import sys,math
from PIL import ImageOps
R='/home/claude/filme/story/ref/'
REF=dict(ada=[('ada_bennett.jpg',(318,72,490,287),(.42,.0,(-1.9,1.6,2.6))),('team.jpg',(330,200,428,322),(.0,.02,(-1.6,2.6,2.6)))],knight=[('crawford_maurer_knight.jpg',(330,238,455,394),(-.10,.0,(1.9,1.9,2.6)))],crawford=[('crawford_maurer_knight.jpg',(66,248,182,393),(.12,.0,(1.9,1.9,2.6)))],bennett=[('ada_bennett.jpg',(474,318,610,488),(-.18,.05,(1.2,1.6,2.8)))],maurer=[('crawford_maurer_knight.jpg',(212,55,312,180),(0,0,(1.9,2.2,2.6)))])
def cmp(s,k,I,js=''):
    s.setup(k,js);w,h=560,700
    H="(()=>{const h=C['%s'].J,m=(h.eyeL.y+h.head.y)/2,a=%f,d=%f;return [[Math.sin(a)*d,m+%f,Math.cos(a)*d],[0,m+.012,.02]]})()"
    f=lambda a,d,up,fov=13.2,W=w,Hh=h,**o:s.shot(1.55,W,Hh,H%(k,a,d,up),None,fov,ext=.9,noao=1,**o)
    for n,b,(a,up,key) in REF.get(k.split('_')[0],[])[:2]:
        I.append(ImageOps.fit(ImageOps.autocontrast(Image.open(R+n).crop(b).convert('L'),1).convert('RGB'),(w,h),Image.LANCZOS));I.append(ImageOps.autocontrast(f(a,1.95,.0+up,key=key).convert('L'),1).convert('RGB'))
    while len(I)%4:I.append(f(-.7,1.95,.03))
    I.append(f(0,1.95,.02));I.append(f(.55,1.95,.04));I.append(f(1.57,1.95,.02))
    m=Image.new('RGB',(w,h));a=f(.2,4.6,.05,5.4,560,350);m.paste(a,(0,0));m.paste(f(-.35,4.6,.05,5.4,560,350),(0,350));I.append(m)
if __name__=='__main__':
    with Stage() as s:
        I=[]
        for k in sys.argv[1].split(','):cmp(s,k,I,sys.argv[3] if len(sys.argv)>3 else '')
        sheet(I,4,sys.argv[2] if len(sys.argv)>2 and sys.argv[2] else S+'cmp.png')
