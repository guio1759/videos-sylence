from dh import *
def fcu(k,js,dx=.10,dz=.42,f=22,dy=.02,an="eyes",ty=-.02):return (B,f"(()=>{{const p=C.c0.at('{an}');return {{pos:[p.x+{dx},p.y+{dy},p.z+{dz}],target:[p.x,p.y+{ty},p.z-.03],fov:{f},near:.01}}}})()",[(k,"c.place(4.4,.5,.25);"+js)])
if __name__=='__main__':
    import sys
    L=[fcu('ada_nome',"c.look([5,1.5,3])"),fcu('ada_nome',"c.look([4.4,1.2,3]);",.12,.22,16,0,ty=0),fcu('ada_nome',"c.setEmotion('sad',1);c.cry(1)"),fcu('ada_nome',"c.speak([{t:0,viseme:'AA'},{t:3,viseme:'AA'}])",0,.30,16,0,'mouth',0),fcu('ada_nome',"c.speak([{t:0,viseme:'OO'},{t:3,viseme:'OO'}])",0,.30,16,0,'mouth',0),fcu('ada_nome',"c.speak([{t:0,viseme:'AA'},{t:3,viseme:'AA'}])",0,.42),
     fcu('knight_beard',"",.15,.5),fcu('crawford_parka',"",.15,.5),fcu('knight_dying',"",.15,.5),fcu('bennett_small',"",.12,.42),fcu('master',"",.2,.5),fcu('knight_weak',"",.15,.5)]
    shots4(L,S+(sys.argv[1] if len(sys.argv)>1 else 'fc.png'),4,760,640)
