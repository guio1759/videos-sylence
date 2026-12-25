import lote2 as L,sys
from concurrent.futures import ThreadPoolExecutor
BA=L.BA
L.S={
'juiz':(['enfermeira'],"Tense dramatic close shot on a football pitch at night in heavy rain: a bald middle-aged referee with a grey goatee, wearing a plain bright yellow referee shirt, presses one finger to his ear listening to an earpiece, eyes wide, serious. Behind him, out of focus, a few football players in sky-blue shirts stand frozen on the green grass with hands on their heads. Cold blue light."),
'onze':(['time'],"Same dirt pitch and same kids in sky-blue t-shirts, funny defeat scene: the seven kids covered in mud lie and sit exhausted on the ground in front of the crooked wooden goal, the small goalkeeper is tangled in the goal net with many balls inside the goal, the curly-haired boy in the center looks at the viewer with an embarrassed smile. Late afternoon light."),
'salto2':(['salto'],"Same moment, same art style, closer shot, low angle: the curly-haired bearded player in the sky-blue shirt with white sleeves at the highest point of his jump, head level near the top center, face determined, about to head a ball. Two defenders wearing shirts with wide HORIZONTAL red and black hoops, stripes running sideways around the torso, one on each side lower than him, stretching. Behind them white goal posts, goal net and green penalty area. Rain, floodlights, dark distant stands. No ball."),
'cabeca':(['adulto'],"Extreme close-up in profile, slow motion moment: "+BA+" heads a classic white and black football with his forehead, eyes closed tight, water drops exploding around the ball, wet curly hair, night, rain, blurred floodlights, blurred white goal and green pitch behind."),
}
with ThreadPoolExecutor(3) as e: list(e.map(L.f,sys.argv[1:] or list(L.S)))
