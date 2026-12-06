import sys,os; sys.path.insert(0,'/home/claude/quiz2'); import voz, scripts
os.makedirs('/home/claude/quiz2/q', exist_ok=True); voz.build('/home/claude/quiz2/q', scripts.QUIZ)
