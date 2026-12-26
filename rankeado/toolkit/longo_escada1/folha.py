import glob,sys
from PIL import Image,ImageDraw
def folha(pref,ks,out,cw=236,ch=133,cols=8):
    im=Image.new("RGB",(cols*cw,len(ks)*(ch+4)),"white"); d=ImageDraw.Draw(im)
    for r,k in enumerate(ks):
        for n in range(cols):
            try: a=Image.open(f"cand/{pref}{k}_{n}.jpg").convert("RGB")
            except Exception: continue
            a.thumbnail((cw,ch)); im.paste(a,(n*cw,r*(ch+4))); d.text((n*cw+3,r*(ch+4)+2),f"{k} {n}",fill="red",stroke_width=2,stroke_fill="white")
    im.save(out)
if __name__=="__main__":
    import json; ks=list(json.load(open("pix.json"))); S=sys.argv[1]
    for i in range(0,len(ks),14): folha("P_",ks[i:i+14],f"{S}/pix{i//14}.jpg")
