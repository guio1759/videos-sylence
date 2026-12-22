from gen import *
import plates as Q
ST, E = Q.ST, Q.E
A={
"casa_fora":"Night. Exterior establishing shot at eye level of ONE humble wooden Amazon hut on short stilts standing alone in a clearing, seen from the front three quarter, old clay tile roof completely visible in the center of the picture, one clay tile is broken leaving a small dark hole in the middle of the roof slope facing us, coconut palms at the sides, sandy yard in the foreground, large empty dark starry sky above, no people, no lights in the sky, no moon",
"casa_dentro":"Night. Interior of a humble wooden Amazon hut, camera INSIDE the room at standing height looking at the back wall, the wooden rafters and the underside of the clay tiles seen from below in the top third of the picture, one small hole in the tiles in the top center through which a bit of starry sky is visible, an EMPTY woven hammock hanging across the room in the center, wooden plank walls, clay water jug, small table with an unlit oil lamp, bare dirt floor, moody blue darkness, no people",
"praia_vazia":"Night. Wide empty Amazon river beach, flat sand in the whole lower half of the picture, calm black bay and low distant tree line at the horizon in the middle, huge starry sky, coconut palms only at the left edge, no people, no objects, no moon, no lights in the sky",
}
if __name__=="__main__": many([((ST+p+E,f"art/{k}.png"),{}) for k,p in A.items()],3)
