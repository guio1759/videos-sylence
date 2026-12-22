from regen import *
R5={
"ombro":(N+FL+"Seen from behind: over the shoulder of a Brazilian air force captain with dark hair in an olive shirt standing on a dark beach, back of his head and shoulders large in the right foreground, two other men standing further ahead near the water, all looking at a huge empty starry sky over a calm black bay, cold blue rim light, no moon, no lights in the sky",[]),
"olhos":(N+"Extreme close up of the wide open frightened eyes and eyebrows of a Brazilian man in his late thirties with dark hair, face lit by cold blue light from the front, black background, sweat on the skin, intense horror comic panel",["ref/cap2.png"]),
"aerea":(N+"High top-down aerial view of a dark empty beach, waves with thin white foam on the left side, four small men standing in a circle of amber lantern light on the sand, all looking straight up, long shadows, footprints on the sand",[]),
"orla":(N+FL+"Side view of a dark beach, three Brazilian soldiers in olive shirts standing in profile full body on the left third looking to the right at the black bay, one lantern on the sand, wide empty starry sky, coconut palms behind them, no moon, no lights in the sky",[]),
"rastro":(N+"Interior of a poor wooden Amazon house in 1977 at night, family of four huddled on the floor in a corner under a blanket, scared faces looking up at the clay tile roof, thin cracks of cold green light entering between the tiles above them",[]),
}
if __name__=="__main__": many([((ST+p+E,f"art/{k}.png"),dict(refs=r)) for k,(p,r) in R5.items()],4)
