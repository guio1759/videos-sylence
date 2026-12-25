"""Separa frente/fundo de cada ilustração (paralaxe 2.5D): img/<k>.jpg -> /home/claude/mundo5/l/<k>_{bg.png,fg.png}"""
import glob,os,cv2,numpy as np
from PIL import Image
from rembg import remove,new_session
O='/home/claude/mundo5/l/';os.makedirs(O,exist_ok=True);s=new_session('u2net')
for f in sorted(glob.glob('img/*.jpg')):
    k=os.path.basename(f)[:-4]; im=Image.open(f).convert('RGB').resize((1152,2016),Image.LANCZOS)
    a=np.array(remove(im,session=s,only_mask=True)); rgb=np.array(im)
    cv2.imwrite(O+k+'_fg.png',cv2.cvtColor(np.dstack([rgb,a]),cv2.COLOR_RGBA2BGRA))
    q=4; sm=cv2.resize(rgb,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA); m=cv2.dilate((cv2.resize(a,(sm.shape[1],sm.shape[0]))>20).astype(np.uint8)*255,np.ones((9,9)))
    fill=cv2.GaussianBlur(cv2.inpaint(sm,m,5,cv2.INPAINT_TELEA),(0,0),3); fill=cv2.resize(fill,(rgb.shape[1],rgb.shape[0]),interpolation=cv2.INTER_CUBIC)
    M=cv2.GaussianBlur(cv2.dilate((a>20).astype(np.float32),np.ones((13,13))),(0,0),3)[...,None]; bg=(rgb*(1-M)+fill*M).astype(np.uint8)
    cv2.imwrite(O+k+'_bg.png',cv2.cvtColor(bg,cv2.COLOR_RGB2BGR)); print(k,round((a>128).mean(),2),flush=True)
