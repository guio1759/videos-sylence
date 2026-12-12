import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, sys.argv[1])
import voz
sys.modules.pop("scripts", None); sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from scripts import NEWS
voz.build(sys.argv[1], NEWS)
