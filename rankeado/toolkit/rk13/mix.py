import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk13/words.json"))
def tw(k, key):
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return 2.4
DU = json.load(open('/home/claude/rk13/durs.json'))
KEY = {1: 'Paraná', 6: 'Bahia', 7: 'Minas', 8: 'três', 9: 'mil', 10: 'quarto'}
def ev(add, starts):
    add("pop_1", 0.25, 0.45)                 # círculo Groenlândia
    add("pop_1", 0.6, 0.45)                  # círculo África
    add("ding", 1.0, 0.25)                   # = mesmo tamanho?
    add("tambor_impacto", 2.0, 0.5)          # carimbo O MAPA MENTE
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11):
        add("pop_1", starts[k] + 1.35, 0.35)  # X no mapa
        add("ding", starts[k] + 0.3 + max(0.8, DU[k] * 0.45), 0.16)   # área fecha
    for k, key in KEY.items(): add("tambor_impacto", starts[k] + tw(k, key) - 0.05, 0.6)
    add("tambor_impacto", starts[10] + tw(10, "coberto") - 0.05, 0.7)
    add("riser", starts[10] - 1.2, 0.35)
    add("tambor_impacto", starts[10] + 0.02, 0.6)
    add("whoosh_boom", starts[11] + 0.05, 0.45)
    t0 = 0.5; step = (tw(11, "catorze") + 0.15 - t0) / 13
    for i in range(14): add("pop_1", starts[11] + t0 + i * step, 0.28)
    add("tambor_impacto", starts[11] + t0 + 13 * step + 0.05, 0.55)
    add("pop_1", starts[12] + 0.6, 0.5); add("pop_1", starts[12] + 0.85, 0.5); add("ding", starts[12] + 1.8, 0.3)
rkmix.build("/home/claude/rk13", "/home/claude/music/Call\\ to\\ Adventure.mp3", mgain=0.07, events=ev)
rkmix.final("/home/claude/rk13", "sc", 13, "/home/claude/rk13/rankeado_13_ilhas.mp4")
