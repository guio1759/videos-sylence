# Short 1 — Andrée (corte do longo an.py)
from an import CFG as _C
CFG = dict(_C); CFG["hook0"] = ('THIS FILM WAS FROZEN', 'FOR 33 YEARS')
CFG["cta_bg"] = 'crash2'
CFG["hook0_y"] = (0.14, 0.215)
S = [
('photo:filmroll', 'This roll of film spent thirty three years in a frozen camp, near the North Pole.'),
('photo:nils|gray', 'It belonged to Nils Strindberg. In eighteen ninety seven, he left in a balloon, with two other men. They were never seen alive again.'),
('photo:kvitoya', 'In nineteen thirty, hunters found their last camp, on an island called White Island. The film was there. Soaked in water.'),
('photo:camera', 'An expert in Stockholm tried to develop it anyway. Nobody knew if anything was left.'),
('develop:crash2|NOT SEEN SINCE 1897', 'And then, this appeared. Their balloon, minutes after it came down on the ice.'),
('develop:bear|1 OF 93 PICTURES', 'Two of the men, with a polar bear.'),
('photo:sledboat', 'Dragging a boat over the ice. Ninety three pictures survived. Not one of the men did.'),
('cta:crash2', 'Full story on the channel. Would you have gone with them?')
]
