from regen import *
X="Same scene, same bed, same room, same clothes and same art style as the reference image. The elderly grandmother has her eyes WIDE OPEN in terror, staring up at the ceiling, mouth slightly open, body completely rigid. The little granddaughter beside her keeps sleeping peacefully with eyes closed. Blue moonlight."
a=[((X,"art/v_avo2.png",768,1344),dict(refs=["art/v_avo.png"])),((X,"art/avo2.png"),dict(refs=["art/avo.png"])),
((ST+"A very old Brazilian Amazon grandmother with white hair sitting in a wooden chair at home at night, telling a story with one raised hand, warm oil lamp light, three grandchildren sitting on the floor listening to her, tender and mysterious mood, full bodies visible"+E,"art/v_conta.png",768,1344),{})]
many(a,3)
