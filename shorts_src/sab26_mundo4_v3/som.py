"""Som: narração + trilha (baixa no vazio, cresce do gol ao fim) + poucos efeitos. Saída /home/claude/mundo6/m/mixn.wav"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/home/claude/w4")
from extra import *
sys.modules.pop("scripts", None); sys.path.insert(0, H_); from scripts import MUNDO
S = Short("/home/claude/mundo6/m", [(s, 1, 0) for s in MUNDO], [], "", "dark", os.environ.get("MUS", "Viral_Historia_usuario"), 0)
S.MUSG = .034; S.DUCK = .5; S.WG = .22; S.total = S.segs[-1][1] + 3.6; g = S.segs
def at(i, w, k=0):
    h = [c["t0"] for c in S.caps if g[i][0] - .05 <= c["t0"] <= g[i][1] + .3 and norm(c["w"]).startswith(norm(w))]; return h[k]
S.SWELL = [(g[7][0], g[10][0], .55), (g[12][0], g[13][0], 1.4), (g[14][0], g[15][0], .6), (at(15, "gol"), S.total, 1.7)]
ev = [("tambor_impacto", 1.05, .28), ("carimbo", at(0, "pulso") + .12, .35), ("chute_bola_1", at(1, "angola") + .1, .25), ("ding", at(3, "ibis"), .16), ("swish_1", at(4, "palmeiras") - .1, .22), ("swish_1", at(4, "corinthians") - .1, .22),
      ("buzzer", at(6, "var") - .1, .16), ("buzzer", at(9, "voce") - .1, .10), ("pop_1", at(10, "sete"), .2), ("tambor_impacto", at(12, "final") - .35, .35), ("ding", at(13, "celular"), .18), ("coracao_batida", g[14][0], .32),
      ("apito_curto", g[15][0] - .1, .16), ("chute_bola_1", g[15][0] + .42, .38), ("whoosh_grave", at(15, "bento") + .1, .22), ("chute_bola_2", at(15, "gol") - .42, .4), ("torcida_grita_gol", at(15, "gol") - .05, .34),
      ("ding", at(16, "nasceu"), .2), ("ding", at(18, "desenho"), .18), ("pop_1", S.total - 3.2, .2)]
S.mix(ev)
