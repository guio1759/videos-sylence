from PIL import Image,ImageFilter
import numpy as np
for f in ("m3","v1"):
    im=Image.open(f+"_c.png")
    if f=="v1":
        r=im.convert("RGB").filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.7)); r.putalpha(im.getchannel("A")); im=r
    a=np.array(im).astype(float); A=Image.fromarray(a[...,3].astype("uint8"))
    al=np.array(A.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.3))).astype(float)
    n=41 if f=="m3" else 25
    e=np.array(Image.fromarray(((a[...,3]<250)*255).astype("uint8")).filter(ImageFilter.MaxFilter(n)).filter(ImageFilter.GaussianBlur(5)))/255.
    R,G,B=a[...,0],a[...,1],a[...,2]; grn=((G>R*.93)&(G>B*1.12)).astype(float)
    if f=="v1": grn[int(a.shape[0]*.32):]=0
    w=np.array(Image.fromarray((grn*e*255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)))/255.
    L=(.3*R+.55*G+.15*B)*.62
    for c,k in ((0,1.08),(1,.97),(2,.95)): a[...,c]=a[...,c]*(1-w)+L*k*w
    a[...,3]=al; o=Image.fromarray(a.clip(0,255).astype("uint8")); o=o.crop(o.getbbox()); o.save(f+"_k.png")
