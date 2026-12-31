from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
im=Image.open('/tmp/capa_0000.00.jpg').convert('RGB'); im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.08); W,H=im.size
F='/home/claude/w/videos-sylence/assets/fonts/Anton-Regular.ttf'
def txt(t,x,y,sz,cor,rot=0):
    f=ImageFont.truetype(F,sz); b=f.getbbox(t,stroke_width=sz//12); L=Image.new('RGBA',(b[2]-b[0]+120,b[3]-b[1]+120),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((60-b[0],60-b[1]),t,font=f,fill=cor,stroke_width=sz//12,stroke_fill=(8,6,14)); L=L.rotate(rot,expand=True,resample=Image.BICUBIC); s=Image.new('L',L.size); s.paste(L.getchannel('A').point(lambda v:int(v*.8))); s=s.filter(ImageFilter.GaussianBlur(26)); im.paste(Image.new('RGB',L.size,(0,0,0)),(x+12,y+22),s); im.paste(L.convert('RGB'),(x,y),L.getchannel('A'))
txt('ELE',30,650,330,(255,255,255),3); txt('OUVIU!',20,960,350,(255,220,10),3)
im.resize((1280,720),Image.LANCZOS).save('/home/claude/saco/capa.jpg',quality=92)
