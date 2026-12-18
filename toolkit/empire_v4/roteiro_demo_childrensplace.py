# DEMO v4 — abertura (cold open) do Children's Place refeita no motor v4, para o usuário comparar com a v2.
import importlib.util
_s = importlib.util.spec_from_file_location("rt_old", "/home/claude/em/roteiro.py"); _o = importlib.util.module_from_spec(_s); _s.loader.exec_module(_o)
TITLE = "DEMO v4"
CHNAME = {"c0": ""}
MUSIC = _o.MUSIC
PHOTOS = dict(_o.PHOTOS); PHOTOS["closing"] = "closing_scene.png"
SCENE_BG = {"THE CHILDREN'S PLACE · SALES · FISCAL 2021": "store2", "OPENING BID FOR THE BRAND NAMES · 2026": "closing"}
HOOK0 = None
END = False
END_Q = _o.END_Q
VOICE2 = "Kore"
CAPS = [
("c0", "Covert_Affair", 0, [
 (("scene", "closing", ""), "This is a Children's Place store. Right now, every single one of them in America is shutting down."),
 (("doc", "UNITED STATES BANKRUPTCY COURT · DISTRICT OF NEW JERSEY", ["In re: The Children's Place, Inc.", "Case No. 26-22682", "Voluntary petition: Chapter 11", "Filed: November 8, 2026"], "CHAPTER 11"),
  "[V2] Case number twenty six, twenty two six eight two. Voluntary petition, Chapter eleven. Filed November eighth, twenty twenty six."),
 (("count", 0, 1.915, "$", "B", "THE CHILDREN'S PLACE · SALES · FISCAL 2021", "gold"), "Which is strange. Because five years ago, this company sold almost two billion dollars of kids' clothes, and posted record profit per share."),
 (("vs", "OCT 2018", "$149", "NOV 2026", "$0.31", 2), "Its stock went from a hundred forty nine dollars a share, to thirty one cents."),
 (("count", 0, 31, "$", "M", "OPENING BID FOR THE BRAND NAMES · 2026", "red"), "And the first offer for its brand names came in at thirty one million dollars."),
 (("big", "BUT WHY?", "it wasn't only the internet"), "So what happened? The easy answer is Amazon. But that's not what decided how this ended."),
 (("count", 0, 92.9, "$", "M", "SPENT BUYING ITS OWN STOCK · FISCAL 2022", "red"), "In twenty twenty two, in a year when its sales were falling and it was losing money, The Children's Place spent ninety two point nine million dollars, buying its own shares."),
 (("chain", ["THE BOOM", "THE BUYBACK", "NO CUSHION", "THE END"], 4), "This is the story of that decision. And of how one bad year became the end of a fifty seven year old company."),
]),
]
