import sys, os; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/r12")
import voz
from scripts import NEWS, V
os.makedirs(f"/home/claude/r12/{V}", exist_ok=True)
voz.build(f"/home/claude/r12/{V}", NEWS)
