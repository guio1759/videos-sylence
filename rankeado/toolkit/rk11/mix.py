import sys; sys.path.insert(0, "/home/claude/videos-sylence/rankeado/toolkit")
import rkmix
def ev(add, starts):
    add("whoosh_boom", 0.35, 0.5)          # X no Saara
    add("pop_1", 1.2, 0.5)                 # ENTÃO QUAL É
    add("ding", 2.4 + starts[0]*0, 0.35)   # 1,7 Brasil
    add("riser", starts[10] - 1.2, 0.35)   # antes do nº1
    add("tambor_impacto", starts[10] + 0.02, 0.6)
    add("tambor_impacto", starts[8] + 0.02, 0.4)
    add("buzzer", starts[8] + 2.6, 0.3)    # só o 3º
    for k in range(1, 12): add("swish_1", starts[k] - 0.03, 0.55)
    for k in range(1, 11): add("ding", starts[k] + 0.3 + 0.55 * 0 + 2.3, 0.18)
    add("pop_1", starts[11] + 0.5, 0.5); add("pop_1", starts[11] + 0.7, 0.5)
rkmix.build("/home/claude/rk11", "/home/claude/music/Crossing\\ the\\ Chasm.mp3", mgain=0.07, events=ev)
rkmix.final("/home/claude/rk11", "sc", 12, "/home/claude/rk11/rankeado_11_desertos.mp4")
