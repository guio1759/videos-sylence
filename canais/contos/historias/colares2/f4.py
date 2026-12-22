from fichas import *
H=" Keep exactly the same person, face, clothes, colors, legs, art style and plain grey background. Change only the hands: both hands are now relaxed and natural, fingers together and gently curled, half closed, seen from the back of the hand, palms turned toward the body. Both arms stay straight and clearly away from the body."
J=[]
for n in ("cap_34","sol_34","dra_34","cor_34","velho_34","cl_a","sol_lado","dra_lado"): J.append((("Edit the reference image."+H,f"ref/r_{n}.png",1024,1344),dict(refs=[f"ref/{n}.png"],force=True)))
many(J,3)
