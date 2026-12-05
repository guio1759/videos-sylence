import sys; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
def ev(add, starts):
    add("whoosh_boom", 0.15, 0.5)            # linha dos 8.000 m
    add("ding", 3.0, 0.3)                    # carimbo "nem tá na lista"
    add("pop_1", 3.0, 0.4)
    for k in range(1, 13): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11): add("ding", starts[k] + 0.3 + 2.0, 0.16)   # número fecha
    add("tambor_impacto", starts[2] + 1.6, 0.4)   # montanha assassina
    add("tambor_impacto", starts[8] + 2.2, 0.4)   # já foi a nº1
    add("tambor_impacto", starts[9] + 1.4, 0.4)   # selvagem
    add("riser", starts[10] - 1.2, 0.35)
    add("tambor_impacto", starts[10] + 0.02, 0.6)
    add("whoosh_boom", starts[11] + 0.05, 0.5)
    add("riser", starts[11] + 0.6, 0.25)
    add("tambor_impacto", starts[11] + 2.85, 0.5)
    add("pop_1", starts[12] + 0.3, 0.5); add("pop_1", starts[12] + 0.55, 0.5); add("ding", starts[12] + 1.6, 0.3)
rkmix.build("/home/claude/rk12", "/home/claude/music/Ascending\\ the\\ Vale.mp3", mgain=0.07, events=ev)
rkmix.final("/home/claude/rk12", "sc", 13, "/home/claude/rk12/rankeado_12_montanhas.mp4")
