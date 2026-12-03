import sys; sys.path.insert(0, '/home/claude/em'); import engine as E
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
W, H = 1920, 1080
img = E.bg(0).copy()
ph = Image.open(E.FOT + E.PH['p2']).convert('RGB')
ph = ph.resize((int(ph.width * 1180 / ph.height), 1180))
ph = ImageEnhance.Contrast(ph).enhance(1.15)
x0 = W - ph.width + 260
mask = Image.fromarray(np.clip(np.linspace(-1.2, 3, ph.width) * 255, 0, 255).astype(np.uint8)[None, :].repeat(ph.height, 0), 'L')
img.paste(ph, (x0, -60), mask)
d = ImageDraw.Draw(img)
# gráfico caindo
pts = [(110, 330), (300, 270), (470, 300), (640, 210), (760, 240), (900, 760)]
import math
d.line(pts[:5], fill=(0,0,0), width=30, joint='curve'); d.line(pts[:5], fill=E.CREAM, width=18, joint='curve')
a=(760,240); b=(880,690); ang=math.atan2(b[1]-a[1], b[0]-a[0]); L=95
tip=(b[0]+L*math.cos(ang), b[1]+L*math.sin(ang)); l=(b[0]+60*math.cos(ang+math.pi/2), b[1]+60*math.sin(ang+math.pi/2)); r=(b[0]+60*math.cos(ang-math.pi/2), b[1]+60*math.sin(ang-math.pi/2))
d.line([a,b], fill=(0,0,0), width=40); d.polygon([tip,l,r], fill=(0,0,0))
d.line([a,b], fill=E.RED, width=26); d.polygon([(tip[0]-6*math.cos(ang),tip[1]-6*math.sin(ang)),(l[0]+8*math.cos(ang+math.pi)*0,l[1]),(r[0],r[1])], fill=E.RED)
f1 = E.fb(330); f2 = E.fb(250)
d.text((70, 380), "$3.8B", font=f1, fill=E.GOLD, stroke_width=10, stroke_fill=(0, 0, 0))
d.text((80, 690), "MISTAKE", font=f2, fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
d.rectangle((80, 960, 700, 975), fill=E.RED)
img.resize((1280, 720), Image.LANCZOS).save('/home/claude/em/out/thumb.jpg', quality=92)
