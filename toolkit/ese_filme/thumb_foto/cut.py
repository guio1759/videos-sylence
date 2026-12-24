from rembg import remove,new_session
from PIL import Image
import sys
s=new_session("isnet-general-use")
for f,k in [("m1",3),("m3",3),("v1",1),("v2",1)]:
    im=Image.open(f+".jpg").convert("RGB"); im=im.resize((im.width*k,im.height*k),Image.LANCZOS)
    if f=="m1": im=im.crop((60*k,30*k,460*k,560*k))
    if f=="m3": im=im.crop((110*k,30*k,400*k,440*k))
    o=remove(im,session=s,post_process_mask=False); o.save(f+"_c.png"); print(f,o.size,o.getbbox())
