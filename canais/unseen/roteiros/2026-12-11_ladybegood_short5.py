# Short 5 (dom 13/12 21:00): Shelley, mais de 100 milhas a pé, carregando os papéis do amigo
from lbg import CFG as _C
CFG = dict(_C); CFG["hook0"] = ("100+ MILES", "ON FOOT. NO WATER.")
S = [
("photo:dunes2", "One man walked more than a hundred miles across the Sahara. With almost no water."),
("photo:crew", "His name was Guy Shelley, a gunner on the bomber Lady Be Good."),
("route:3", "In April nineteen forty three, his crew bailed out over the desert, thinking it was the sea. They started walking north."),
("route:4", "After five days, five men couldn't go on. Shelley and two others kept walking, to find help."),
("zoom:sandsea|0.35|0.4", "Ahead of them was the Calanscio Sand Sea. Dunes, as far as anyone could see."),
("meter:0.1", "In that heat, a man with no water is expected to last about two days."),
("route:5", "In nineteen sixty, searchers found Shelley, deep in the dunes. In his pocket were his friend Ripslinger's papers. He had carried them for him."),
("bigtext:100+|MILES ON FOOT", "More than a hundred miles. And he never let go of his friend's papers."),
("cta:disc", "Full story on the channel. How far do you think you could walk?"),
]
