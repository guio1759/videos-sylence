# Short 4 (dom 13/12 13:00): 2 AM, saltaram achando que era o mar; o avião a 16 milhas
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("APRIL 5, 1943", "2:00 AM")
S = [
("photo:b24|night", "April fifth, nineteen forty three. Two in the morning. The engines of an American bomber start to cough."),
("stamp:dark|BAIL OUT", "The pilot gives the order. Jump."),
("route:2", "Nine men jump into the dark. They believe the sea is right below them."),
("photo:dunesv", "They land on sand."),
("route:2", "And the empty bomber keeps flying south on its own, for another sixteen miles."),
("photo:tail", "Then it comes down, wings level, and slides to a stop. Almost gently."),
("list:WATER · ON BOARD|RADIO · WORKING|SHADE · UNDER THE WINGS", "On board, there was water. A working radio. Shade."),
("hook:THEY NEVER|FOUND IT", "The crew never knew it was there. They walked the other way."),
("cta:disc", "Full story on the channel. Would you have searched for the plane?"),
]
