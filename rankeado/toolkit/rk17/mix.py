import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk17/words.json"))
def tw(k, key, dflt=2.4):
    for w in W[k]:
        if w["w"].lower().strip(".,!?:") == key.lower(): return w["t0"]
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return dflt
KEY = {1: "reino", 2: "nova", 3: "itália", 4: "vietnã", 5: "alemanha", 6: "espanha", 7: "frança", 8: "chile", 9: "colômbia", 10: "peru"}
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    add("tambor_impacto", 0.08, 0.5)
    for i in range(10): add("pop_1", 0.15 + i * 0.28, 0.22)       # estados acendendo
    add("ding", tw(0, "dez"), 0.3)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11):
        add("pop_1", starts[k] + 0.25, 0.45)                       # pino cai
        add("ding", starts[k] + 0.6, 0.22)                         # % sobe
        add("tambor_impacto", starts[k] + tw(k, KEY[k]) - 0.12, 0.55)  # carimbo
    add("riser", starts[10] - 1.0, 0.25)
    add("pop_1", starts[11] + tw(11, "sul") - 0.1, 0.45)
    add("pop_1", starts[11] + tw(11, "sudeste") - 0.1, 0.45)
    add("whoosh_boom", starts[11] + tw(11, "amazonas") - 0.1, 0.45)
    add("tambor_impacto", starts[11] + tw(11, "maior") - 0.1, 0.6)
    add("pop_1", starts[12] + tw(12, "sim") - 0.1, 0.5); add("pop_1", starts[12] + tw(12, "sim") + 0.15, 0.5)
rkmix.build("/home/claude/rk17", "/home/claude/music/Funkorama.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk17", "sc", 13, "/home/claude/rk17/rankeado_17_estados.mp4")
