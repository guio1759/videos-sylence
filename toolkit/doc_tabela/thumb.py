import sys; sys.argv=['brs.py','c6','x']
src=open('/home/claude/doc/brs.py').read().split('if __name__')[0]; exec(src)
from PIL import ImageEnhance
img=Image.new('RGBA',(W,H),(0,0,0,255))
kb_p=fotokey('mineirao'); bgp=cover(photo(kb_p),1.1).convert('RGBA'); bgp=ImageEnhance.Brightness(bgp).enhance(0.45); img.paste(bgp,(0,0))
img.alpha_composite(Image.new('RGBA',(W,H),(120,10,20,110)))
# tabela final de fundo, inclinada
tb=Image.new('RGBA',(W,H),(0,0,0,0)); table(tb,38,38,1,('BOT','INT'),x0=60,y0=110,label=False)
tb=tb.crop((40,90,1010,1060)).rotate(-6,expand=True,resample=Image.BICUBIC); tb.putalpha(Image.eval(tb.getchannel('A'),lambda v:int(v*0.55)))
img.alpha_composite(tb,(1050,40))
img.alpha_composite(vig(170))
for k,(c,x,rot) in enumerate([('BOT',1240,-10),('INT',1640,8)]):
    lg=logo(c,330).rotate(rot,expand=True,resample=Image.BICUBIC)
    a=lg.getchannel('A').filter(ImageFilter.MaxFilter(13)); st=Image.new('RGBA',lg.size,(255,255,255,255)); st.putalpha(a)
    paste(img,st,x,560,1); paste(img,lg,x,560,1)
# seta para baixo
d=ImageDraw.Draw(img); 
for x in (1240,1640): d.polygon([(x-70,790),(x+70,790),(x,900)],fill=(230,30,40),outline=(255,255,255)); d.rectangle((x-30,720,x+30,792),fill=(230,30,40))
paste(img,text_el('2 GIGANTES',F('anton',250),AMB,16),560,360,1,1.0,-3)
paste(img,text_el('CAÍRAM',F('anton',300),(255,255,255),18),560,640,1,1.0,-3)
paste(img,chip('BRASILEIRÃO 2026',58,INK,AMB),420,900,1)
img.convert('RGB').resize((1280,720),Image.LANCZOS).save('/home/claude/doc/thumb/thumb.jpg',quality=92)
print('ok')
