import numpy as np,glob,os,struct
from PIL import Image,ImageDraw
def rgbe(fn):
    d=open(fn,'rb').read();i=d.index(b'\n\n')+2;j=d.index(b'\n',i);h,w=int(d[i:j].split()[1]),int(d[i:j].split()[3]);p=j+1;b=np.frombuffer(d,np.uint8);o=np.zeros((h,w,4),np.uint8)
    for y in range(h):
        p+=4
        for c in range(4):
            x=0
            while x<w:
                n=int(b[p]);p+=1
                if n>128:n-=128;o[y,x:x+n,c]=b[p];p+=1
                else:o[y,x:x+n,c]=b[p:p+n];p+=n
                x+=n
    return o[...,:3].astype(np.float32)*np.exp2(o[...,3:].astype(np.float32)-136)
if __name__=='__main__':
    I=[]
    for f in sorted(glob.glob('hdri/*.hdr')):
        a=rgbe(f)[:1024];np.save('/tmp/claude-0/'+os.path.basename(f)[:-4]+'.npy',a.astype(np.float16));a=a[::3,::3];a=a/np.percentile(a.mean(2),70)*.55;a=(a/(1+a*.5));im=Image.fromarray((np.clip(a,0,1)**.4545*255).astype(np.uint8)[:, :]);ImageDraw.Draw(im).text((5,5),os.path.basename(f),fill=(255,0,0));I.append(im)
    w,h=I[0].size;c=Image.new('RGB',(w*3,h*((len(I)+2)//3)))
    for i,m in enumerate(I):c.paste(m,(i%3*w,i//3*h))
    c.save('/tmp/claude-0/sky.jpg')
