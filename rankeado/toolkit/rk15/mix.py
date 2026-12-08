import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk15/words.json"))
def tw(k, key, dflt=2.4):
    for w in W[k]:
        if w["w"].lower().strip(".,!?:") == key.lower(): return w["t0"]
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return dflt
DU = json.load(open('/home/claude/rk15/durs.json'))
KEY = {1: "burj", 2: "quarenta", 3: "empatada", 4: "foto", 5: "geleira", 6: "selva", 7: "barco", 8: "três", 9: "novecentos", 10: "doze"}
def ev(add, starts):
    add("pop_1", 0.05, 0.5)
    add("tambor_impacto", tw(0, "escondida") - 0.05, 0.55)
    add("ding", tw(0, "dez") , 0.3)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11):
        D = DU[k]; fall = max(0.8, min(1.6, D * 0.38))
        add("whoosh_1", starts[k] + 0.6, 0.25)                     # barril caindo
        add("tambor_impacto", starts[k] + 0.6 + fall, 0.35)        # splash
        add("tambor_impacto", starts[k] + tw(k, KEY[k]) - 0.05, 0.45)
    for i in range(12): add("tique", starts[10] + tw(10, "quase") + i * 0.12, 0.25)
    add("riser", starts[11] - 1.0, 0.3)
    add("whoosh_boom", starts[11] + 0.02, 0.45)
    add("tambor_impacto", starts[11] + tw(11, "mar") - 0.05, 0.6)
    add("tambor_impacto", starts[11] + tw(11, "três") - 0.05, 0.6)
    add("tambor_impacto", starts[11] + tw(11, "vinte") - 0.05, 0.6)
    add("pop_1", starts[12] + 0.4, 0.5); add("ding", starts[12] + tw(12, "comenta") - 0.05, 0.35)
rkmix.build("/home/claude/rk15", "/home/claude/music/Crossing\\ the\\ Chasm.mp3", mgain=0.07, events=ev)
rkmix.final("/home/claude/rk15", "sc", 13, "/home/claude/rk15/rankeado_15_cachoeiras.mp4")
