from cu4 import *
S='/tmp/claude-0/-home-claude-videos-sylence/6bca67b5-9811-5569-bb70-708049af6317/scratchpad/'
B='beach_camp:june_morning';P="c.place(4.4,0,.5);"
def at(x,y,z,tx,ty,tz,f):return dict(pos=[4.4+x,y,z],target=[4.4+tx,ty,tz],fov=f)
def hd(x,y,z,f,dy=0,k='c0'):return f"(()=>{{const p=C['{k}'].at(C['{k}'].tr.emo?'eyes':'head',C['{k}'].tr.emo?0:[0,.1,.2]);return {{pos:[p.x+{x},p.y+{y},p.z+{z}],target:[p.x,p.y+{dy},p.z-.03],fov:{f}}}}})()"
