from regen import *
W="the same man of the reference image (messy dark hair, short beard, grey button shirt)"
a=[((ST+N+"High angle view: "+W+" lying on his back on the red dirt ground at night, paralyzed, eyes wide open staring up, mouth slightly open, arms spread, old shotgun lying beside him, whole scene flooded by red light from above, no blood, no wounds"+E,"art/vermelho.png"),dict(refs=["art/espingarda.png"],force=True)),
((ST+"Daytime, inside a poor wooden Amazon house: "+W+" lying weak in a simple bed under a blanket, eyes open and exhausted, his worried wife sitting on the bed side holding his hand, dusty light from a small window, somber"+E,"art/cama.png"),dict(refs=["art/espingarda.png"])),
((ST+N+"Full body of "+W+" standing on a wooden porch in front of a wooden house, aiming an old shotgun up at the empty dark sky toward the upper right corner, tense angry scared face clearly visible, cold cyan rim light from the upper right, palm trees, no moon"+E,"art/v_esp.png",768,1344),dict(refs=["art/espingarda.png"],force=True))]
many(a,3)
