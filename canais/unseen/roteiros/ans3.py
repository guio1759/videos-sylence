# Short 3 — Andrée (corte do longo an.py)
from an import CFG as _C
CFG = dict(_C); CFG["hook0"] = ('JULY 11, 1897', 'SOMETHING GOES WRONG')
CFG["cta_bg"] = 'launch'
CFG["hook0_y"] = (0.1, 0.175)
S = [
('photo:launch2', 'July eleventh, eighteen ninety seven. Three men take off for the North Pole, in a hydrogen balloon.'),
('photo:crew', 'Their leader, Andrée, says he can steer it, by dragging heavy ropes across the ice.'),
('stamp:launch|ROPES LOST', 'But in the first few minutes, the ropes pull the basket down into the water. Then big sections twist loose, and fall off.'),
('bigtext:1,600|pounds, gone', 'The balloon loses about sixteen hundred pounds. It shoots up, much too high.'),
('photo:launch|gray', 'Now nobody can steer it. And nobody can stop it.'),
('photo:crash2', 'Sixty five hours later, it is lying on the frozen sea. Hundreds of miles from help.'),
('photo:sledblocks', 'What happened next stayed a secret, for thirty three years.'),
('cta:launch', 'Full story on the channel. Cut the ropes, or stay home?')
]
