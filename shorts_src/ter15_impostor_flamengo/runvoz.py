import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, sys.argv[1])
import voz
from scripts import QUIZ
voz.build(sys.argv[1], QUIZ)
