# Short 2 (sáb 12/12 13:00): a resposta certa à pergunta errada (rumo 330°)
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("THE RIGHT ANSWER", "THAT KILLED NINE MEN")
S = [
("photo:b24|night", "Just before midnight, an American bomber asked its base one question. Where are we?"),
("quote:BEARING: 330°|OR WAS IT 150°?", "The radio answered. Three hundred thirty degrees. It was correct. But the station couldn't tell if the plane was in front of it, or behind it."),
("route:1", "The Lady Be Good had already passed the coast. It was flying south. Away from home."),
("photo:dunes|night", "Below them, the desert was black and flat. At night, it looked exactly like the sea."),
("bigtext:2|HOURS INTO THE SAHARA", "So they kept flying, for two more hours, waiting for a coast that was already behind them."),
("stamp:dark|BAIL OUT", "When the fuel ran out, nine men jumped. They thought they were over the Mediterranean."),
("cta:disc", "They landed on sand. Full story on the channel. Would you have trusted the radio?"),
]
