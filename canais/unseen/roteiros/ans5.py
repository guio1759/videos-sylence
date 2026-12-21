# Short 5 — Andrée (corte do longo an.py)
from an import CFG as _C
CFG = dict(_C); CFG["hook0"] = ('THEY HAD FOOD', 'AND THEY DIED ANYWAY')
CFG["cta_bg"] = 'bear'
CFG["hook0_y"] = (0.11, 0.18)
S = [
('photo:bear', 'These two men had food. They had fuel. And they had guns. Not long after this picture, they were dead.'),
('photo:crash2', 'In eighteen ninety seven, their balloon came down on the frozen Arctic Ocean. They walked for more than two months.'),
('photo:kvitoya', 'They finally reached solid ground, on White Island. And within days, all three were gone.'),
('list:Bad meat?|Stove fumes?|The cold?|A polar bear?', 'Was it parasites, in the bear meat? Fumes from the stove? The cold? Or did a polar bear attack them?'),
('stamp:dark|NO SAMPLES', 'The bodies were found in nineteen thirty. But they were cremated, and no samples were kept.'),
('photo:memorial', 'So more than a century later, nobody can prove what really happened here.'),
('cta:bear', 'Full story on the channel. The cold, or the bear?')
]
