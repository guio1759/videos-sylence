from dh import *
L=[]
def an(k,z,js='',d=1.):return (B,dict(pos=[4.4+z*2.6*d,z*1.15,.9+z*2.9*d],target=[4.4,z*.72,.9],fov=30),[(k,"c.place(4.4,.9,0);"+js)])
def fc(k,z,js='',a=(.55,.10,1.5),f=22):return (B,f"(()=>{{const h=C.c0.at('head',[0,.02,.25]);return {{pos:[h.x+{z*a[0]},h.y+{z*a[1]},h.z+{z*a[2]}],target:[h.x,h.y,h.z],fov:{f}}}}})()",[(k,"c.place(4.4,.9,0);"+js)])
L=[an('bear',1.15),fc('bear',1.15),fc('bear',1.15,"c.setPose('alert');",(1.5,.05,.35)),an('bear',1.15,"c.setPose('rear')",1.5),an('vic',.24),fc('vic',.24),an('vic',.24,"c.setPose('sit')"),an('vic',.24,"c.setPose('curl')"),an('dog',.62),fc('dog',.62),an('fox',.32),fc('fox',.32)]
if __name__=="__main__":shots4(L,S+'d6.png',4,900,640)
