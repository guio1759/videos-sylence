# Short 6 (seg 14/12 13:00): Woravka, o paraquedas que não abriu e o cantil ainda com água
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("HIS CANTEEN", "STILL HAD WATER")
S = [
("photo:dunes|night", "When nine men jumped from a bomber over the Sahara, eight of them found each other in the dark. One never answered."),
("dossier:crew|J. WORAVKA|BOMBARDIER|LADY BE GOOD|!MISSING", "His name was John Woravka. The others fired flares and called his name. Nothing."),
("route:3", "So they started walking without him. For seventeen years, nobody knew where he was."),
("year:1960", "In August nineteen sixty, a search team finally found him. About twelve miles from the plane."),
("quote:HIS PARACHUTE|NEVER FULLY OPENED.", "His parachute had never fully opened. He died when he landed."),
("bigtext:1|QUART OF WATER LEFT", "And his canteen still held almost a quart of water. The water his friends were dying for."),
("cta:disc", "Full story on the channel. Which crewman's fate hits you hardest?"),
]
