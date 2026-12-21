# Short 4 — Andrée (corte do longo an.py)
from an import CFG as _C
CFG = dict(_C); CFG["hook0"] = ('HE DID THE MATH', 'THEN HE QUIT')
CFG["cta_bg"] = 'ekholm'
CFG["hook0_y"] = (0.6, 0.675)
S = [
('photo:ekholm', 'The man on the left was supposed to fly to the North Pole, in a balloon. His name was Nils Ekholm.'),
('photo:station', 'In eighteen ninety six, while they waited for the wind, he measured how fast the balloon was losing gas.'),
('bigtext:8,000,000|needle holes', 'It was leaking, through about eight million tiny needle holes in the seams.'),
('list:His boss: 30 days|His math: 17 days', 'His boss said it would fly for thirty days. His numbers said seventeen.'),
('stamp:dark|SECRET GAS', 'Then he learned that his boss had been secretly ordering extra gas, to top it up. So he quit.'),
('photo:crew', 'One year later, three other men took off. This is them.'),
('photo:crash2', 'The balloon came down after less than three days. None of them made it home.'),
('cta:crash2', 'Full story on the channel. Would you have quit too?')
]
