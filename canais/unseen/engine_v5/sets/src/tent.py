# Tents: canvas shell, frame, dressing. Irradiance per vertex baked in Cycles for each light state.
import sys;sys.path.insert(0,'py');from kit import *
import mathutils
pi=np.pi
CV='canvas|d9cdb2|.95|0|.5||.22'
def prof(W,wh,rh):
    """v 0..1 around the section from right foot (x=+W/2) over the ridge to left foot"""
    pts=np.array([[W/2+.06,0],[W/2,wh],[0,rh],[-W/2,wh],[-W/2-.06,0]]);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];return pts,d
def shell(W,L,wh,rh,seed,dw,dh):
    pts,d=prof(W,wh,rh);tot=d[-1];r=np.random.RandomState(seed);nt=5
    def sag(z):return .5-.5*np.cos((z/L+.5)*nt*2*pi)
    def f(u,v):
        z=(u-.5)*L;s=v*tot;x=np.interp(s,d,pts[:,0]);y=np.interp(s,d,pts[:,1]);roof=np.clip(np.minimum(s-d[1],d[3]-s)/.25,0,1);t=np.where(s<d[2],(s-d[1])/(d[2]-d[1]),(d[3]-s)/(d[3]-d[2]));t=np.clip(t,0,1)
        q=sag(z);P3=np.stack([x*0+s*1.1,z*1.9,0*z],-1).reshape(-1,3);n=n3(P3,1.1,seed).reshape(z.shape);wr=np.sin(z*23+4*np.sin(s*2.1+seed)+n*2.5)*np.exp(-t*3.2)*roof
        dep=roof*(.075*np.sin(t*pi)+.045*q*(1-t)*np.sin(np.clip(t*2.2,0,1)*pi/2)+.012*wr+.018*n*np.sin(t*pi));ridge=.035*np.sin((z/L+.5)*pi);side=np.where(s<d[2],1.,-1.)
        nx,ny=side*(rh-wh),W/2;l=np.hypot(nx,ny);x=x-dep*nx/l;y=y-dep*ny/l-ridge*t**2
        wall=1-np.clip((np.minimum(s,tot-s))/wh,0,1);inw=(1-roof)*np.sin(np.clip(np.minimum(s,tot-s)/wh,0,1)*pi)*(.035+.02*q+.012*np.sin(z*13+seed+n*2));x=x-side*inw;y=np.where(s<d[1],y,y);y=y-(.02*q)*(np.exp(-((s-d[1])/.12)**2)+np.exp(-((s-d[3])/.12)**2))
        return np.stack([x,np.maximum(y,-.03),z],-1)
    uv=lambda u,v:(u*L/8.,v*tot/8.)
    o=[sheet(f,55,63,CV,uv=uv).tag(cloth=1)]
    top=lambda x:rh-(rh-wh)*np.abs(x)/(W/2)-.0
    def gab(z,s,x0,x1,y0=None,nu=24,nv=26):
        def g(u,v):
            x=x0+(x1-x0)*u;b=0 if y0 is None else y0(x);y=b+(top(x)-b)*v;n=n3(np.stack([x*1.5,y*1.1,0*x+s],-1).reshape(-1,3),1.2,seed+5).reshape(x.shape);bul=.05*np.sin(np.clip(y/rh,0,1)*pi)*(1-(x/(W/2))**2)+.012*np.sin(x*19+n*2+y*2)*(1-v)+.012*n;return np.stack([x,y,z-s*bul*(1-.7*np.abs(2*v-1)**3)],-1)
        return sheet(g,nu,nv,CV,uv=lambda u,v:((x0+(x1-x0)*u)/8+.31*s,((0 if y0 is None else y0(x0+(x1-x0)*u))*(1-v)+v*top(x0+(x1-x0)*u))/8)).tag(cloth=1)
    o.append(gab(-L/2,-1,-W/2,W/2,nu=44));o+=[gab(L/2,1,-W/2,-dw),gab(L/2,1,dw,W/2),gab(L/2,1,-dw,dw,lambda x:dh+0*x,12,10)]
    # seams (folded, stitched) every .74 m, hems, rope at the eaves and ridge
    k=int(L/.74)
    for i in range(k+1):
        u=(i+.5)/(k+1);o.append(sheet(lambda a,v:f(u+(a-.5)*.030/L*1.0,v)+np.array([0,.0,0])+0,3,60,'canvas|c4b594|.95|0|.6||.22').m(k=(1.004,1.004,1)).tag(cloth=1,seam=1))
    # patches
    for i in range(7):
        u0,v0=r.rand()*.8+.1,r.choice([.22,.32,.68,.78,.1,.9])+r.rand()*.05;a,b=.05+.05*r.rand(),.03+.03*r.rand();c=['b9a57e','a99672','cdbd98','8f8a78','9b7f5c'][i%5];o.append(sheet(lambda u,v:f(u0+(u-.5)*a+(v-.5)*.01,v0+(v-.5)*b),7,7,f'canvas|{c}|.95|0|1||.12').m(k=(.994,.996,1)).tag(cloth=1,seam=1))
    return o,f,top
def frame(W,L,wh,rh,dw,dh,f):
    o=[];D=DRIFT;o.append(seg((0,rh-.075,-L/2-.18),(0,rh-.075,L/2+.18),[.036,.033,.030],D,10,14,.02,.05))
    o.append(seg((.02,0,-L/2+.07),(0,rh-.10,-L/2+.07),[.038,.030],D,10,8,.02,.06));
    for s in(-1,1):
        o.append(seg((s*(dw+.08),0,L/2-.07),(s*.02,rh-.05,L/2-.07),[.036,.028],D,10,8,.012,.06))
        o.append(seg((s*(W/2-.10),wh-.05,-L/2+.03),(s*(W/2-.10),wh-.06,L/2-.03),[.027,.030,.024],D,9,12,.018,.06))
        for z in(-L/2+.12,0,L/2-.12):o.append(seg((s*(W/2-.05),0,z),(s*(W/2-.10),wh+.02,z),[.027,.022],D,9,6,.01,.06));o.append(ring(.036,.006,ROPE,(s*(W/2-.10),wh-.05,z),'z',10))
    o.append(seg((-W/2+.12,wh-.02,-L/2+.09),(W/2-.12,wh-.02,-L/2+.09),.024,D,9,10,.014,.06))
    return o
def guy(W,L,wh):
    o=[]
    for s in(-1,1):
        for i in range(5):
            z=(i/4-.5)*L*.98;a=np.array([s*W/2,wh+.01,z]);b=np.array([s*(W/2+1.15),.03,z*1.04]);o.append(seg(a,b,.006,ROPE,5,6,0));o.append(seg(b+[s*.05,-.12,0],b+[-s*.03,.10,0],[.020,.014],DRIFT,7,3,0,.1))
    return o
def furs(P,n,L,col,seed,comb,w=.004,grav=.55,mask=None):q=scatter(P,int(n*(2.5 if n>6000 else 1.75)),seed,mask);return fur(*q,L*1.25,FURM,(w*.5+.0028)*(.46 if n>6000 else .55),grav,comb,col,.20,seed)
def pelt(cx,cz,w,l,y,col,seed,mat='leather|6b5444|.9|0|1||.4',n=2600,L=.030,ang=0,topo=None):
    c,s=math.cos(ang),math.sin(ang)
    def f(u,v):
        a=(u-.5)*2;b=(v-.5)*2;e=1+.10*np.sin(a*5+seed)*np.abs(b)+.08*np.sin(b*6+seed*2)*np.abs(a);x=a*w/2*e*(1-.18*np.abs(b)**2+.08*np.sin(b*4));z=b*l/2*e;X=cx+x*c+z*s;Z=cz-x*s+z*c;Y=y+(topo(X,Z) if topo else 0)+.006*np.sin(x*21+seed)+.008*np.sin(z*13+seed);return np.stack([X,Y,Z],-1)
    P=sheet(f,18,22,mat);P.orient=1;orient(P);return[P,furs(P,n,L,col,seed,(.25*s,.1,.7*c),mask=lambda c_,n_:n_[:,1]>.05)]
def stove(x,z,rh,seed=1):
    S='iron|5a5553|.55|.55|.7||.5';o=[box(.42,.012,.62,S,(x,.335,z),bev=.004,sub=5),box(.42,.012,.62,S,(x,.075,z),bev=.004)]
    o+=[box(.012,.26,.60,S,(x+s*.203,.205,z),bev=.004,sub=5) for s in(-1,1)]+[box(.40,.26,.012,S,(x,.205,z-.30),bev=.004,sub=4)]
    # front with a fire opening (door separate) 20 x 13 cm, plus draught slots
    zf=z+.302;o+=[box(.40,.075,.012,S,(x,.2975,zf),bev=.004,sub=4),box(.40,.055,.012,S,(x,.1025,zf),bev=.004,sub=4),box(.10,.13,.012,S,(x-.15,.195,zf),bev=.004),box(.10,.13,.012,S,(x+.15,.195,zf),bev=.004)]
    o+=[seg((x+a*.17,0,z+b*.25),(x+a*.165,.08,z+b*.25),[.012,.016],S,8,3) for a in(-1,1) for b in(-1,1)];pz=z-.18
    zz=np.linspace(.335,rh+.62,14);o.append(lathe(np.r_[[[0.066,.335],[.066,.35],[.056,.352]],np.c_[.054+.0025*(np.sin(zz*22)>.8),zz][1:]],S,20).m(None,(x,0,pz)));o+=[ring(.057,.004,S,(x,y,pz),n=20) for y in(.80,1.30,1.80)]
    o+=[lathe([[.0,rh+.75],[.05,rh+.70],[.10,rh+.665],[.10,rh+.655],[0,rh+.66]],S,18).m(None,(x,0,pz)),box(.34,.004,.34,'plate|9a9894|.5|.7|1||.4',(x,rh-(.0)-.02,pz),bev=.001) if 0 else box(.10,.02,.012,S,(x,.345,z+.31),bev=.004)]
    o+=[ring(.075,.0025,S,(x,.3425,z+.12),n=28,s=4),ring(.055,.0025,S,(x,.3425,z-.02),n=28,s=4)]
    fire=[lump(.05,'iron|2a2422|.9|0|1||.3',2,.2,3,seed=i,t=(x+dx,.115+dy,z+dz),k=(1.5,.6,.7)) for i,(dx,dy,dz) in enumerate([(-.06,0,.16),(.06,.01,.13),(0,.035,.12),(.03,.0,.22),(-.04,.0,.24)])]
    return o,fire
def door_stove(x,z):
    S='iron|5a5553|.55|.55|.7||.5';h=(x-.105,.195,z+.312);o=[box(.215,.145,.010,S,(.105,0,0),bev=.004,sub=3),box(.05,.018,.02,S,(.195,0,.014),bev=.004)];o+=[box(.006,.070,.013,'iron|100c0b|.9|0|0||.5',(.07+i*.023,-.012,.0005),bev=.001) for i in range(4)];return o,h
def bunk(cx,cz,w,l,h,seed,colA,colB,mk=1):
    """driftwood bed box, spruce-bough/sack mattress, furs; head toward -z. mattress top = h"""
    o=[];x0,x1,z0,z1=cx-w/2,cx+w/2,cz-l/2,cz+l/2
    for x in(x0,x1):o.append(seg((x,h-.13,z0-.05),(x,h-.12,z1+.05),[.05,.045,.05],DRIFT,11,12,.012,.05));o.append(seg((x,h-.24,z0),(x,h-.235,z1),.036,DRIFT,9,8,.012,.06))
    for x in(x0,x1):
        for z in(z0+.05,z1-.05):o.append(seg((x+.0,0,z),(x,h+.06,z),[.048,.042],DRIFT,10,5,.01,.06))
    for z in(z0,z1):o.append(seg((x0-.04,h-.13,z),(x1+.04,h-.13,z),.043,DRIFT,10,6,.01,.05));o.append(seg((x0,h-.25,z),(x1,h-.25,z),.035,DRIFT,9,6,.01,.05))
    o+=[box(.20,.02,l*.98,PLANK,(x0+.13+i*(w-.26)/3,h-.13,cz),bev=.005,wob=.002,sub=6) for i in range(4)]
    def matt(u,v):
        a=(u-.5)*2;b=(v-.5)*2;P3=np.stack([a*1.2,b*2.2,0*a],-1).reshape(-1,3);n=n3(P3,1.3,seed).reshape(a.shape);y=h-.115+.115*(1-np.abs(a)**6)*(1-np.abs(b)**10)+.012*n;return np.stack([cx+a*w/2*.95,y,cz+b*l/2*.965],-1)
    o.append(sheet(matt,22,36,'weave|b3a58a|.95|0|1||.14'));tp=lambda X,Z:0
    return o,(x0,x1,z0,z1)
def coverlet(cx,cz,w,l,h,col,seed,n,bodyh=.0,L=.035,drop=.16,mat='leather|7a6250|.9|0|1||.4',side=-1):
    """fur blanket over a (possibly occupied) bed; hangs over the edge on `side`"""
    def f(u,v):
        a=(u-.5)*2;b=(v-.5)*2;body=bodyh*np.exp(-(a*1.9+.0)**4)*(.75+.25*np.cos(b*2.2-.5))*np.clip((1.02-np.abs(b))*6,0,1);x=cx+a*w/2;y=h+.025+body+.012*np.sin(a*9+seed+b*3)+.010*np.sin(b*13+seed)+.05*np.exp(-((b+1)/.10)**2);
        over=np.clip((side*a-.86)/.14,0,1);x=np.where(over>0,cx+side*(w/2*.86+.10*np.sin(over*pi/2)),x);y=y-drop*over**1.3*(1+.25*np.sin(b*7+seed));ov=np.clip((b-.9)/.1,0,1);y=y-.12*ov;return np.stack([x,y,cz+b*l/2+.015*np.sin(a*6+seed)],-1)
    P=sheet(f,30,40,mat);orient(P);return[P,furs(P,n,L,col,seed,(.1,-.1,.75),w=.0085,mask=lambda c,n_:1.*(n_[:,1]>-.2))]
def pillow(x,y,z,seed,m='weave|cfc3a6|.95|0|1||.14',k=(1.5,.55,.95)):return lump(.16,m,3,.10,1.6,seed,(x,y,z),k)
def shelf_goods():return[]
def coat(px,py,pz,col,seed,ruff=(.75,.70,.62),yaw=pi/2,L=.92,mat='leather|%s|.9|0|1||.4',ncol=None):
    """parka hanging from a peg (peg point = loop); faces +z before yaw"""
    def f(u,v):
        a=u*2*pi;y=-v*L;w=np.interp(v,[0,.06,.16,.30,.55,.85,1],[.045,.10,.185,.175,.19,.235,.25]);t=np.interp(v,[0,.08,.3,1],[.03,.07,.085,.10]);fl=.022*np.sin(a*6+seed)*v**1.2;return np.stack([(w+fl)*np.sin(a),y-.02*np.cos(a*2+seed)*v,(t+fl*.6)*np.cos(a)+.05*v],-1)
    B=sheet(f,41,26,mat%col);S=[]
    for s in(-1,1):S.append(rod([[s*.14,-.17,.0],[s*.215,-.28,.03],[s*.235,-.45,.04],[s*.225,-.62,.06],[s*.215,-.70,.07]],[.068,.066,.060,.056,.060],mat%col,14,noise=.03))
    h=lump(.115,mat%col,3,.06,2,seed,(0,-.055,.035),(1.05,.95,.62));o=[B,*S,h];P,N=scatter(h,900,seed,lambda c,n:np.exp(-((np.hypot(c[:,0],(c[:,1]+.06))-.085)/.03)**2)*(c[:,2]>.03));o.append(fur(P,N,.075,FURM,.009,.25,col=ruff,seed=seed))
    a=np.linspace(0,2*pi,700);r=np.random.RandomState(seed);o.append(fur(np.c_[.25*np.sin(a),-L+.02*r.rand(700),.10*np.cos(a)+.05],np.c_[np.sin(a),-.6+0*a,np.cos(a)],.05,FURM,.007,.3,col=np.array(ruff)*.75,seed=seed+1))
    if ncol is None:P,N=scatter(B,3600,seed,lambda c,n:1.*(np.linalg.norm(n,axis=1)>0));c=np.array([int(col[i:i+2],16)/255 for i in(0,2,4)]);o.append(fur(P,N,.032,FURM,.0032,.5,comb=(0,-1.6,0),col=c*1.0,seed=seed+3))
    M=eu(0,yaw,0);
    for p in o:
        p.m(M,(px,py,pz))
        if p.N is not None:p.N=p.N@M.T
    return o
from props_helpers import *
def build(name,cfg,states):
    W,L,wh,rh,dw,dh=cfg['dim'];sh,f,top=shell(W,L,wh,rh,cfg['seed'],dw,dh);groups={'shell':sh,'frame':frame(W,L,wh,rh,dw,dh,f),'guys':guy(W,L,wh)};groups.update(cfg['dress'](W,L,wh,rh));K=Kit();allp=[p for g in groups.values() for p in g]
    for p in allp:
        orient(p)
        if not getattr(p,'isfur',0):split_smooth(p,40)
    inner=[p for g,k in groups.items() if g not in('guys',) for p in k];ao(inner,.45,36,0,power=1.1);ao(groups['guys'],.2,16,0)
    lm=bake(inner,groups,cfg,states)
    for g,L_ in groups.items():
        by={}
        for p in L_:by.setdefault(p.mat,[]).append(p)
        for i,(m,Q) in enumerate(by.items()):
            o=0;F=[]
            for p in Q:F.append(p.F+o);o+=len(p.P)
            cat=lambda a:np.concatenate([getattr(p,a) for p in Q]);uv=cat('UV');uv[:,1]=1-uv[:,1];at={}
            if g!='guys':
                for k,s in enumerate(states):at[f'_LM{k}']=np.concatenate([p.lm[s] for p in Q])
            K.g.mesh(f'{g}#{i}',cat('P'),cat('N'),uv,np.concatenate(F),K.mat(m),color=np.c_[cat('col'),cat('ao')],attrs=at)
        K.stats[g]=sum(len(p.F) for p in L_)
    K.save(f'../out/{name}.glb')
def bake(parts,groups,cfg,states):
    import time
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=192;sc.cycles.device='CPU';sc.cycles.max_bounces=6;sc.cycles.diffuse_bounces=5;sc.cycles.sample_clamp_indirect=6;sc.render.threads_mode='FIXED';sc.render.threads=2
    def B(P):return np.c_[P[:,0],-P[:,2],P[:,1]]
    def mk(nm,PL,alb,transl):
        V=np.concatenate([p.P for p in PL]);N=np.concatenate([p.N for p in PL]);o=0;F=[]
        for p in PL:F.append(p.F+o);o+=len(p.P)
        F=np.concatenate(F);me=bpy.data.meshes.new(nm);me.from_pydata(B(V).tolist(),[],F.tolist());me.update();me.validate();a=me.color_attributes.new('lm','FLOAT_COLOR','POINT');me.color_attributes.active_color=a;ob=bpy.data.objects.new(nm,me);sc.collection.objects.link(ob);m=bpy.data.materials.new(nm);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();out=nt.nodes.new('ShaderNodeOutputMaterial');d=nt.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*alb,1)
        if transl:t=nt.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.80,.70,.52,1);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.42;nt.links.new(d.outputs[0],mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0])
        else:nt.links.new(d.outputs[0],out.inputs[0])
        me.materials.append(m);return ob
    cloth=[p for p in parts if getattr(p,'cloth',0) and not getattr(p,'seam',0)];seam=[p for p in parts if getattr(p,'seam',0)];fu=[p for p in parts if getattr(p,'isfur',0)];sol=[p for p in parts if p not in cloth and p not in seam and p not in fu]
    obs=[(mk('cloth',cloth,(.62,.55,.42),1),cloth),(mk('sol',sol,(.30,.22,.15),0),sol)]
    fl=bpy.data.meshes.new('fl');fl.from_pydata([(-30,-30,-.02),(30,-30,-.02),(30,30,-.02),(-30,30,-.02)],[],[(0,1,2,3)]);fo=bpy.data.objects.new('fl',fl);sc.collection.objects.link(fo);fm=bpy.data.materials.new('f');fm.use_nodes=True;fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.35,.33,.31,1);fl.materials.append(fm)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];res={}
    for p in parts:p.lm={}
    for s,cf in states.items():
        for o in[o for o in sc.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
        bg.inputs[0].default_value=(*cf['sky'],1);bg.inputs[1].default_value=1
        for(k,pos,col,pw,sz)in cf['lights']:
            l=bpy.data.lights.new('l',k);l.color=col;l.energy=pw;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o)
            if k=='SUN':l.angle=sz;o.rotation_mode='QUATERNION';d=np.array([pos[0],-pos[2],pos[1]]);o.rotation_quaternion=mathutils.Vector(d).to_track_quat('Z','Y')
            elif k=='AREA':l.shape='RECTANGLE';l.size,l.size_y=sz;o.location=(pos[0],-pos[2],pos[1]);o.rotation_euler=(pi/2,0,pi) if len(pos)<4 else (0,0,0);o.rotation_euler=mathutils.Vector((0,-1,.12)).to_track_quat('-Z','Z').to_euler()
            else:l.shadow_soft_size=sz;o.location=(pos[0],-pos[2],pos[1])
        for ob,PL in obs:
            t0=time.time();bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob;sc.render.bake.use_pass_direct=True;sc.render.bake.use_pass_indirect=True;sc.render.bake.use_pass_color=False;bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS')
            a=ob.data.color_attributes['lm'];c=np.zeros(len(a.data)*4,np.float32);a.data.foreach_get('color',c);c=c.reshape(-1,4)[:,:3];i=0
            for p in PL:p.lm[s]=c[i:i+len(p.P)].copy();i+=len(p.P)
            print(name_,s,ob.name,len(c),'mean',c.mean(0).round(3),'max',c.max().round(2),round(time.time()-t0,1),flush=True)
        from scipy.spatial import cKDTree
        P=np.concatenate([p.P for p in sol]);C=np.concatenate([p.lm[s] for p in sol]);T=cKDTree(P);cP=np.concatenate([p.P for p in cloth]);cC=np.concatenate([p.lm[s] for p in cloth]);cT=cKDTree(cP)
        for p in seam:p.lm[s]=cC[cT.query(p.P)[1]]
        for p in fu:
            r=p.P.reshape(-1,5,3)[:,0];d,i=T.query(r,k=6);p.lm[s]=np.repeat(C[i].mean(1),5,0)
    return None
GS='canvas|8f8369|.95|0|1||.22'
def floor(W,L,seed):
    def g(u,v):x=(u-.5)*(W+.05);z=(v-.5)*(L+.05);n=n3(np.stack([x*1.1,z*1.1,0*x],-1).reshape(-1,3),1.1,seed).reshape(x.shape);return np.stack([x,.006+.010*(n+.6)*np.clip((L/2+.05-np.abs(z))*5,0,1)*np.clip((W/2+.05-np.abs(x))*5,0,1),z],-1)
    P=sheet(g,46,56,GS,uv=lambda u,v:(u*W/4,v*L/4));return[P]
def peg(x,y,z,s):return[seg((x-s*.02,y,z),(x+s*.085,y+.035,z),[.011,.009],DRIFT,8,4,0),box(.012,.05,.05,PLANK,(x-s*.012,y,z),bev=.003)]
def dress_main(W,L,wh,rh):
    g={'floor':floor(W,L,3)+pelt(-1.30,-.55,1.05,1.15,.03,(.52,.40,.30),4,n=3600)+pelt(.15,.35,1.15,.85,.028,(.74,.68,.58),7,ang=1.4,n=3400)}
    st,fire=stove(-.12,-1.72,rh);d,h=door_stove(-.12,-1.72);g['stove']=st;g['fire']=fire;g['stovedoor@%.4f,%.4f,%.4f'%h]=[p.m(None,h) for p in d]
    b,_=bunk(1.32,-.25,.95,2.15,.45,5,0,0);g['bunk']=b+[pillow(1.32,.56,-1.12,3)]+pelt(1.32,-.2,.98,1.9,.455,(.62,.52,.42),21,n=2200)
    g['coverlet']=coverlet(1.32,.32,.98,1.25,.45,(.36,.26,.19),11,7600,bodyh=.24,L=.040)
    g['coverletFlat']=coverlet(1.32,.32,.98,1.25,.45,(.36,.26,.19),11,7600,bodyh=.05,L=.040)
    g['adabed']=pelt(-1.42,-1.62,.92,1.5,.10,(.40,.29,.21),31,n=4200,L=.036)+[lump(.42,'weave|a4967a|.95|0|1||.14',3,.05,seed=5,t=(-1.42,.02,-1.62),k=(1.02,.22,1.75))]+[pillow(-1.45,.15,-2.18,8)]
    o=[seg((-.92,0,.22),(-.90,1.97,.20),[.042,.036],DRIFT,10,10,.012,.06)];
    for z in(.45,.82,1.19,1.56):o+=peg(-1.80,1.32,z,1)
    for z in(.95,1.42):o.append(seg((1.86,1.17,z),(1.755,1.20,z),.006,RUST,6,3))
    o+=[seg((-1.86,1.18,2.05),(-1.77,1.21,2.05),.005,RUST,6,3)]
    a=np.array([-1.75,1.36,-1.90]);b_=np.array([1.70,1.42,-2.15]);u=np.linspace(0,1,24)[:,None];o.append(rod(a+(b_-a)*u-np.c_[0*u,.10*4*u*(1-u),0*u],.004,ROPE,5));g['rig']=o
    M_=HIDE
    def hang(x,kind,c):
        q=(x+1.75)/3.45;y=1.36+.06*q-.40*q*(1-q);z=-1.90-.25*q;L_=[]
        if kind=='sock':L_=[rod([[0,0,0],[0,-.14,0],[0,-.26,.005],[0,-.30,.05],[0,-.31,.11]],[.045,.042,.040,.043,.03],'weave|%s|.95|0|1.3||.09'%c,12,flat=.45)]
        else:L_=[lump(.05,HIDE,3,.03,seed=4).warp(lambda P:np.stack([P[:,0]*(.8+.2*(P[:,1]<0))+np.where(P[:,0]>.02,.03*np.exp(-(P[:,1]/.018)**2),0),-P[:,1]*1.6-.09,P[:,2]*.45],1))]
        return[p.m(eu(0,.3*np.sin(x*9),0),(x,y,z)) for p in L_]
    g['laundry']=hang(-1.0,'sock','8c8474')+hang(-.84,'sock','8c8474')+hang(.45,'mit',0)+hang(.62,'mit',0)+hang(.95,'sock','6b4a40')+hang(1.10,'sock','6b4a40')
    for i,(z,c,r) in enumerate([(.45,'b39c78',(.80,.74,.65)),(.82,'8a6a48',(.55,.45,.36)),(1.19,'a5906c',(.62,.54,.46)),(1.56,'94805e',(.70,.64,.55))]):g[f'coat{i+1}']=coat(-1.70,1.32,z,c,40+i,r)
    g['stores']=[p for q in[(1.52,2.05,.40,.58,.24,2),(1.20,2.12,.36,.50,.26,5),(1.55,1.72,.34,.44,.24,8)] for p in sackp(*q)]+[box(.52,.30,.36,PLANK,(.95,.15,-2.05),eu(0,.1),sub=4),box(.46,.26,.34,PLANK,(.98,.43,-2.07),eu(0,-.12),sub=4),box(.44,.38,.40,PLANK,(.58,.19,-1.10),eu(0,.06),sub=4),box(.50,.34,.36,PLANK,(-1.62,.17,.02),eu(0,.05),sub=4)]
    g['firewood']=[rod(np.c_[-.95+.0*np.arange(6)+dx,0*np.arange(6)+dy,np.linspace(-2.25,-1.80,6)+dz],[.05,.046,.05],DRIFT,10,noise=.07,seed=i) for i,(dx,dy,dz) in enumerate([(-.12,.06,0),(0,.06,.02),(.12,.06,-.03),(-.06,.15,.01),(.06,.15,0),(0,.235,.02)])]
    return g
def sackp(x,z,w,h,d,seed):
    def f(u,v):
        a=u*2*pi;q=np.interp(v,[0,.04,.2,.6,.80,.88,.94,1],[.0,.72,1,.93,.60,.20,.30,.42]);e=lambda x:np.sign(x)*np.abs(x)**.72;y=np.interp(v,[0,.05,.8,1],[0,.012,h*.86,h]);s=np.sin(v*pi)*.5+.5;wr=1+.035*np.sin(a*5+seed+v*3)*s+.05*np.sin(a*11+seed*2)*np.exp(-((v-.84)/.16)**2);return np.stack([x+w/2*q*e(np.cos(a))*wr,y+.012*np.sin(a*2+seed)*v,z-d/2*q*e(np.sin(a))*wr],-1)
    return[sheet(f,41,26,'weave|d2c6aa|.95|0|1||.13'),ring(.24*w/2*1.1,.005,ROPE,(0,h*.855+.012,0),n=20).m(None,k=(1,1,d/w)).m(None,(x,0,z))]
def dress_second(W,L,wh,rh):
    g={'floor':floor(W,L,9)+pelt(-.35,.35,1.0,.95,.028,(.76,.70,.60),17,n=3600)}
    st,fire=stove(-.62,-1.12,rh);d,h=door_stove(-.62,-1.12);g['stove']=st;g['fire']=fire;g['stovedoor@%.4f,%.4f,%.4f'%h]=[p.m(None,h) for p in d]
    b,_=bunk(.86,-.62,.86,2.0,.38,15,0,0);g['bunk']=b+[pillow(.86,.48,-1.42,13,'weave|c2ccd0|.95|0|1||.13')]+pelt(.86,-.55,.90,1.8,.385,(.72,.64,.54),23,n=2200)
    g['coverlet']=coverlet(.86,.0,.90,1.18,.38,(.40,.28,.20),19,7000,bodyh=.17,L=.038);g['coverletFlat']=coverlet(.86,.0,.90,1.18,.38,(.40,.28,.20),19,7000,bodyh=.03,L=.038)
    o=[box(.92,.020,.20,PLANK,(-.1,1.02,-1.72),bev=.004,sub=5),box(.92,.020,.20,PLANK,(-.1,.66,-1.72),bev=.004,sub=5)]+[seg((x,0,-1.74),(x,1.12,-1.74),.020,DRIFT,8,6) for x in(-.54,.34)]
    for z in(.30,.62,.94):o+=peg(-1.30,1.10,z,1)
    o+=[seg((1.37,1.02,z),(1.27,1.05,z),.006,RUST,6,3) for z in(.62,1.05)];g['rig']=o
    g['coat1']=coat(-1.20,1.10,.94,'7a5238',44,(.80,.74,.66),L=.80)
    g['stores']=[box(.56,.44,.42,PLANK,(-.98,.22,-.10),eu(0,.05),sub=5),box(.46,.30,.36,PLANK,(1.10,.15,1.30),eu(0,-.08),sub=4),box(.40,.26,.32,PLANK,(1.12,.43,1.32),eu(0,.1),sub=4),box(.40,.36,.34,PLANK,(.20,.18,-1.36),eu(0,.04),sub=4)]+[p for q in[(-1.12,1.42,.36,.52,.24,2),(-.82,1.52,.30,.42,.22,6)] for p in sackp(*q)]
    g['firewood']=[rod(np.c_[-1.12+dx+0*np.arange(6),0*np.arange(6)+dy,np.linspace(-1.55,-1.12,6)+dz],[.045,.042,.045],DRIFT,10,noise=.07,seed=i) for i,(dx,dy,dz) in enumerate([(-.10,.05,0),(0,.05,.0),(.10,.05,0),(-.05,.13,.0),(.05,.13,0),(0,.21,0)])]
    return g
W_=(1,.47,.17)
def stv(x,z,p):return('AREA',(x,.20,z+.335),W_,p,(.20,.13))
from bake_dirs import d_
MAIN=dict(dim=(4.0,5.0,1.35,2.55,.48,1.92),seed=3,dress=dress_main)
SEC=dict(dim=(3.0,3.8,1.15,2.30,.42,1.72),seed=8,dress=dress_second)
import sys
which=sys.argv[1:] or['main','second']
if 'main' in which:
    name_='main';build('tent_main',MAIN,dict(sick=dict(sky=(.004,.007,.016),lights=[stv(-.12,-1.72,26)]),first=dict(sky=(.004,.006,.012),lights=[stv(-.12,-1.72,16),('POINT',(-.05,1.62,.35),(1,.58,.25),26,.05),('POINT',(.60,.55,-1.03),(1,.55,.22),4,.03)]),june=dict(sky=(.55,.66,.80),lights=[('SUN',d_(-18,15),(1,.76,.48),9,.03)])))
if 'second' in which:
    name_='second';build('tent_second',SEC,dict(june=dict(sky=(.55,.66,.80),lights=[('SUN',d_(-72,9),(1,.76,.48),9,.03)]),aug=dict(sky=(.62,.72,.85),lights=[('SUN',d_(-50,26),(1,.86,.66),8,.03)]),night=dict(sky=(.05,.06,.08),lights=[stv(-.62,-1.12,14)])))
