import sys; sys.path.insert(0, "/home/claude/work/common"); import cfimg
P = ("Cinematic dark horror digital painting, ultra detailed, an elderly Brazilian grandmother with white hair in a bun and a rosary, "
     "standing outside a farmhouse kitchen door at night, face half lit by cold blue moonlight, unnaturally wide pale eyes staring at the viewer, "
     "a faint unsettling smile, misty dark background, placed on the right side of the frame, empty dark space on the left, no text, no letters")
for i in range(2): cfimg.gen(P, f"img/thumb_bg{i}.jpg", steps=8, style=False)
print("ok")
