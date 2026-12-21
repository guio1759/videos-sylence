# Short 2 — Andrée (corte do longo an.py)
from an import CFG as _C
CFG = dict(_C); CFG["hook0"] = ('THEY FOUND THIS PHOTO', 'IN THE ARCTIC ICE')
CFG["cta_bg"] = 'lovers'
CFG["hook0_y"] = (0.16, 0.245)
S = [
('photo:anna', 'This torn photograph was found on a frozen island in the Arctic, in nineteen thirty. It had been there for thirty three years.'),
('photo:lovers', 'Her name was Anna Charlier. The man who carried it was Nils Strindberg. They were engaged.'),
('photo:launch', 'In eighteen ninety seven, Nils left in a balloon, for the North Pole. He never came back.'),
('photo:lovers|gray', 'Anna waited for years. In the end, she married another man, and moved away.'),
('photo:nils|gray', 'Then, thirty three years later, his body was found. He was still identified by his engagement ring.'),
('stamp:dark|HER HEART', 'When Anna died, she left one strange instruction. Her heart was taken out, and placed in a small silver box.'),
('photo:grave', 'The rest of her is buried in England. But her heart is here, in Stockholm. Next to Nils.'),
('cta:lovers', 'Full story on the channel. Did she ever stop loving him?')
]
