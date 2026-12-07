import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk14/words.json"))
def tw(k, key, dflt=2.4):
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return dflt
DU = json.load(open('/home/claude/rk14/durs.json'))
KEY = {1: "seiscentos", 2: "peixe", 3: "inteirinho", 4: "fundo", 5: "comprido", 6: "todinho", 7: "guarda", 8: "nilo", 9: "papel"}
def ev(add, starts):
    add("pop_1", 0.05, 0.5)                                   # ? aparece
    add("tambor_impacto", tw(0, "mar") - 0.05, 0.55)          # SE CHAMA MAR
    add("tambor_impacto", tw(0, "só") - 0.05, 0.5)            # 2 = 1
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in list(range(1, 10)) + [11]:
        add("pop_1", starts[k] + 0.7, 0.3)                    # alvo travado
        add("ding", starts[k] + 0.3 + max(0.8, DU[k] * 0.45), 0.15)   # área fecha
    for k, key in KEY.items(): add("tambor_impacto", starts[k] + tw(k, key) - 0.05, 0.5)
    add("riser", starts[10] - 1.0, 0.3)
    add("whoosh_boom", starts[10] + 0.02, 0.45)               # PLOT TWIST
    add("tambor_impacto", starts[10] + tw(10, "só") - 0.05, 0.6)
    add("ding", starts[10] + tw(10, "cento") + 1.3, 0.3)
    add("riser", starts[11] - 1.2, 0.35); add("tambor_impacto", starts[11] + 0.02, 0.65)
    add("tambor_impacto", starts[11] + tw(11, "salgada") - 0.05, 0.6)
    add("tambor_impacto", starts[11] + tw(11, "mato") - 0.05, 0.6)
    add("pop_1", starts[12] + 0.5, 0.5); add("pop_1", starts[12] + 0.75, 0.5); add("ding", starts[12] + 1.6, 0.3)
rkmix.build("/home/claude/rk14", "/home/claude/music/Impact\\ Prelude.mp3", mgain=0.07, events=ev)
rkmix.final("/home/claude/rk14", "sc", 13, "/home/claude/rk14/rankeado_14_lagos.mp4")
