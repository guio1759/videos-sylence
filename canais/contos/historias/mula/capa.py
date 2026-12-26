from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
im=Image.open('/tmp/ref2/capa_0000.00.jpg').convert('RGB'); im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.08); W,H=im.size
F='/home/claude/videos-sylence/assets/fonts/Anton-Regular.ttf'
def txt(t,x,y,sz,cor,rot=0):
    f=ImageFont.truetype(F,sz); b=f.getbbox(t,stroke_width=sz//13); L=Image.new('RGBA',(b[2]-b[0]+80,b[3]-b[1]+80),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((40-b[0],40-b[1]),t,font=f,fill=cor,stroke_width=sz//13,stroke_fill=(10,4,16)); L=L.rotate(rot,expand=True,resample=Image.BICUBIC); s=Image.new('RGBA',L.size,(0,0,0,0)); s.putalpha(L.getchannel('A').point(lambda v:int(v*.75))); s=s.filter(ImageFilter.GaussianBlur(16)); im.paste(Image.new('RGB',L.size,(0,0,0)),(x+8,y+14),s.getchannel('A')); im.paste(L.convert('RGB'),(x,y),L.getchannel('A'))
txt('FECHE',10,640,190,(255,255,255),3); txt('A BOCA!',10,820,190,(255,214,10),3)
im.resize((1280,720),Image.LANCZOS).save('/home/claude/mula/capa.jpg',quality=93)
