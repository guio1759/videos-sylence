from fichas import *
P="Edit image 1: keep exactly the same pose, body, clothes, colors and grey background. Change only the head: clean shaven cheeks and chin, no beard, only a thick black mustache, short neat 1970s military haircut, same face as the man of image 2, strict side profile facing right. No shadow on the floor."
many([((P,"ref/cl_a.png",1024,1344),dict(refs=["ref/cap_lado2.png","ref/cap2.png"])),((P,"ref/cl_b.png",1024,1344),dict(refs=["ref/cap_lado2.png"]))],2)
