# Short 3 (sáb 12/12 21:00): o diário do co-piloto, dia a dia
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("HIS LAST 8 DAYS", "WRITTEN IN A DIARY")
S = [
("photo:dunesv|gray", "No help yet. Very cold night. That's the last thing Robert Toner ever wrote."),
("photo:crew", "He was the co-pilot of an American bomber that came down in the Sahara in nineteen forty three."),
("route:3", "The crew thought they were near the coast. So they walked north. The sea was four hundred miles away."),
("date:04-09-1943|DAY 5", "Day five. Very little water. One parachute left."),
("date:04-10-1943|DAY 6", "Day six. Really weak now. Can't walk."),
("date:04-11-1943|DAY 7", "Day seven. Still waiting for help. Still praying."),
("quote:NO HELP YET,|VERY COLD NITE.", "Day eight was the last entry. After that, the pages are empty."),
("bigtext:17|YEARS LATER", "The diary was found seventeen years later, in his pocket, next to four of his crewmates."),
("cta:disc", "Full story on the channel. Could you have lasted eight days?"),
]
