import sys, json; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
W = json.load(open("/home/claude/rk18/words.json"))
def tw(k, key, dflt=2.4):
    for w in W[k]:
        if w["w"].lower().strip(".,!?:") == key.lower(): return w["t0"]
    for w in W[k]:
        if key.lower() in w["w"].lower(): return w["t0"]
    return dflt
NUMS = set("oitenta noventa cento".split())
def firstnum(k, d=1.0):
    for j, w in enumerate(W[k]):
        if j >= 2 and w["w"].lower().strip(".,!?:") in NUMS: return w["t0"]
    return d
NOTE = {3: "fim", 4: "europa", 5: "campeão", 6: "subiu", 7: "manhattan", 8: "ásia", 9: "internacionais"}
def flaps(add, t, n=8, g=0.12):
    for i in range(n): add("tecla", t + i * 0.045, g, 0.12)
def ev(add, starts):
    add("whoosh_boom", 0.0, 0.4)
    flaps(add, 0.15, 14, 0.1)
    add("tambor_impacto", starts[0] + tw(0, "errar") - 0.1, 0.5)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.5)
    for k in range(1, 11):
        s = starts[k]
        flaps(add, s + 0.25, 10, 0.12)              # painel
        add("whoosh_2", s + 0.1, 0.25)                # persiana
        add("pop_1", s + 0.17, 0.45)                  # selo
        t0 = max(0.6, firstnum(k) - 0.1)
        flaps(add, s + t0, 12, 0.1); add("ding", s + t0 + 0.65 + 0.06 * 10, 0.22)
        if k in NOTE: add("carimbo", s + tw(k, NOTE[k], 3) - 0.05, 0.6)
    add("riser", starts[10] - 1.2, 0.25)
    add("carimbo", starts[10] + max(1.0, tw(10, "primeiro", 0.5)), 0.6)
    add("tambor_impacto", starts[10] + tw(10, "dia", 6) - 0.35, 0.6)
    add("carimbo", starts[11] + tw(11, "um", 1.6) - 0.05, 0.55)
    add("whoosh_2", starts[11] + tw(11, "quarenta", 2.6) - 0.1, 0.35)
    add("tambor_impacto", starts[11] + tw(11, "metade", 4) - 0.1, 0.6)
    add("pop_1", starts[12] + tw(12, "dubai", 1.2) - 0.1, 0.5); add("pop_1", starts[12] + tw(12, "dubai", 1.2) + 0.25, 0.5)
rkmix.build("/home/claude/rk18", "/home/claude/musica/Hustle.mp3", mgain=0.08, events=ev)
rkmix.final("/home/claude/rk18", "sc", 13, "/home/claude/rk18/rankeado_18_aeroportos.mp4")
