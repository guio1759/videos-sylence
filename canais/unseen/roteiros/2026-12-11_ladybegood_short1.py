# Short "porta de entrada" do longo Lady Be Good (9:16, ~50 s)
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("FOUND IN THE SAHARA", "NO ONE ON BOARD")
S = [
("photo:c60c", "In nineteen fifty eight, oil workers spotted an American bomber in the middle of the Sahara."),
("photo:c60d", "The machine guns still worked. The radio still worked. The coffee still tasted like coffee."),
("stamp:c60b|NO ONE", "But there was no one on board."),
("route:2", "Fifteen years earlier, its crew had jumped out at night, thinking they were over the sea."),
("route:3", "They were four hundred miles inland. So they started walking north."),
("quote:NO HELP YET,|VERY COLD NITE.", "The co-pilot kept a diary. His last entry says, no help yet. Very cold night."),
("route:5", "Eight of the nine men were eventually found. One was never found."),
("cta:disc", "The full story is on the channel. Would you have stayed, or walked?"),
]
