import sys, os; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3")
import voz
sys.modules.pop("scripts", None); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import QUIZ
voz.build(sys.argv[1], QUIZ)
