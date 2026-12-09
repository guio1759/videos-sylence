import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk16/words.json"))
def tw(k, key, dflt=2.4):
    for w in W[k]:
        if w["w"].lower().strip(".,!?:") == key.lower(): return w["t0"]
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return dflt
DU = json.load(open('/home/claude/rk16/durs.json'))
KEY = {2: "empatada", 3: "maior", 4: "contrário", 5: "oceano", 6: "nossa", 7: "vulcões", 8: "mercúrio", 9: "metano", 10: "brasil"}
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.45)
    add("pop_1", tw(0, "planeta") - 0.15, 0.5)
    add("tambor_impacto", tw(0, "pódio") - 0.05, 0.5)
    for i in range(10): add("pop_1", starts[0] + tw(0, "dez") + i * 0.07, 0.18)
    add("ding", tw(0, "dez"), 0.3)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11):
        add("whoosh_2", starts[k] + 0.18, 0.35)            # carta virando
        add("pop_1", starts[k] + 0.45, 0.4)                # entra no álbum
        for i in range(6): add("tique", starts[k] + 0.55 + i * 0.22, 0.18)   # diâmetro contando
        add("ding", starts[k] + 1.9, 0.28)
        if k in KEY: add("tambor_impacto", starts[k] + tw(k, KEY[k]) - 0.05, 0.45)
    add("riser", starts[10] - 1.0, 0.25)
    add("whoosh_boom", starts[11] + 0.02, 0.45)
    add("pop_1", starts[11] + 0.2, 0.5)
    add("pop_1", starts[11] + tw(11, "ganimedes") - 0.4, 0.5)
    add("pop_1", starts[11] + tw(11, "titã") - 0.4, 0.5)
    add("tambor_impacto", starts[11] + tw(11, "maiores") - 0.05, 0.6)
    add("pop_1", starts[12] + tw(12, "sim") - 0.1, 0.5); add("ding", starts[12] + tw(12, "comenta") - 0.05, 0.35)
rkmix.build("/home/claude/rk16", "/home/claude/music/Floating\\ Cities.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk16", "sc", 13, "/home/claude/rk16/rankeado_16_luas.mp4")
