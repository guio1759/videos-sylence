# Short 4 (qui 17/12 13:00): minuto a minuto
from hx import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("DECEMBER 6, 1917", "8:46 AM")
S = [
("photo:waterfront", "December sixth, nineteen seventeen. Halifax, Canada. Two ships are about to meet in a narrow channel."),
("clock:8:46:00|COLLISION", "Eight forty six. They collide. It's barely a scrape."),
("fire:montblanc|ON FIRE", "But one of them is carrying explosives. And now it's on fire."),
("zoom:map|0.62|0.4", "Her crew jumps into the lifeboats and rows away as fast as they can. They know what's coming."),
("clock:8:55:00", "Eight fifty five. The burning ship drifts against a pier in the city. Crowds gather to watch."),
("clock:9:04:35", "Nine oh four, and thirty five seconds."),
("shock:cloud|DETONATION", "The biggest explosion humans had ever made, until the atomic bomb."),
("cta:pier8", "Full story on the channel. What would you have done in those eighteen minutes?"),
]
