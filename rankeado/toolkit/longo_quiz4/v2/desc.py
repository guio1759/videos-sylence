import json, re, sys
from roteiro import S
from dados import P
import render as R
du = json.load(open("durs.json")); st = [0]
for d in du: st.append(st[-1] + d)
ts = lambda x: f"{int(x)//60}:{int(x)%60:02d}"; meta = json.load(open("../fotos/meta.json")); vc = json.load(open("vidcred.json"))
nm = {1: "Aquecimento (fácil)", 2: "Esquentou (médio)", 3: "Só gênio (difícil)", 4: "Bônus: vale 2 pontos"}; cap = ["0:00 Só uma dessas 3 frases é verdade"]
for k, s in enumerate(S):
    if s[0] == "regras": cap.append(ts(st[k]) + " Como jogar")
    if s[0] == "fase": cap.append(f"{ts(st[k])} {nm[s[1]]}")
    if s[0] == "meio" and s[1] == "girafa": cap.append(ts(st[k]) + " Rodada relâmpago")
    if s[0] == "fim": cap.append(ts(st[k]) + " Placar final")
sp = [x for p in P for x in (p["m"], p["r"])] + ["f:mara", "v:198984@4", "v:52177@0", "f:muralha", "v:140144@0", "v:271375@0", "f:terra"]
fo = list(dict.fromkeys(x[2:] for x in sp if x.startswith("f:"))); vi = list(dict.fromkeys(x[2:].split("@")[0] for x in sp if x.startswith("v:")))
cl = lambda a: re.sub(r"\.mw-parser-output.*$|©|Unknown author(?=Unknown)", "", a).replace("Unknown author", "autor desconhecido").strip()
sn = lambda f: re.sub(r"\.(jpg|png|JPG|jpeg)$", "", f.replace("_", " "))[:42].strip()
t = ("VERDADE ou LOROTA? São 30 frases sobre recordes do mundo, e o Lorota, o robô com o nariz que cresce quando a frase é mentira, vai tentar te enganar. Chama alguém pra jogar: quem perder, lava a louça.\n\nQuantos pontos você fez, de 33? Comenta o placar e qual lorota te pegou!\n\n" + "\n".join(cap) +
 "\n\nDados conferidos em: Guinness World Records, NASA, NOAA, USGS, UNESCO, ONU, WMO/Guinness, National Weather Service, National Geographic, Council on Vertical Urbanism, CIA World Factbook, AWF, Olympics.com, WorldAtlas, Geology.com, Scientific American, Prefeitura de São Paulo, Dicio e Wikipédia."
 "\n\nFotos (Wikimedia Commons):\n" + "\n".join(f"• {sn(meta[k]['file'])}: {cl(meta[k]['artist'])[:38]} ({meta[k]['license'].strip()})" for k in fo) +
 "\n\nVídeos (Pixabay): " + ", ".join(dict.fromkeys(vc[v]["user"] for v in vi)) + ".\nLorota, animações e ilustrações: Rankeado BR. Alguns vídeos de espaço e animais são animações.\n\n#quiz #verdadeoumentira #conhecimentosgerais")
open("descricao.txt", "w").write(t.replace("WMO/Guinness, ", "")); print(len(t)); print(t)
