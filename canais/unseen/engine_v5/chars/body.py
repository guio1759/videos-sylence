# Stylised body/head from the CC0 base: proportions, morph shapes, skin mesh + painted skin texture.
import numpy as np,io
from PIL import Image
from mh import *
from glb import split
import paint as pt
C=apply(V0,macro(.5,.5)) # canonical landmarks space (constant per vertex)
CJ=joints(C);CT=tails(C);EYC=[C[group(f'helper-{s}-eye')].mean(0) for s in'lr']
def mask_uv(n):
    im=np.asarray(Image.open(D+f'/textures/mpfb_{n}.jpg').convert('L'))/255.;H,W=im.shape;o=np.zeros(len(V0));f=np.isin(FG,['body']);vt=FT[f].ravel();v=F[f].ravel()
    np.maximum.at(o,v,im[np.clip(((1-VT[vt,1])*H).astype(int),0,H-1),np.clip((VT[vt,0]*W).astype(int),0,W-1)]);return o
LIPS=mask_uv('lips');INM=mask_uv('inside-mouth');EARS=mask_uv('ears');NAIL=mask_uv('fingernails')
HW=WT[:,BI['head']].copy();EYV=[group(f'helper-{s}-eye') for s in'lr']
LASH=np.unique(F[np.char.find(FG.astype(str),'eyelashes')>=0])
for g in('helper-l-eye','helper-r-eye','helper-upper-teeth','helper-lower-teeth','helper-tongue'):HW[group(g)]=1
HW[LASH]=1
from scipy.interpolate import PchipInterpolator as PCH
LIPX=[0,.006,.011,.016,.0195,.022,.0235,.03];LIPY=[.6848,.6852,.6856,.6852,.6845,.6837,.6832,.6826]
def lipline(ax):return np.interp(ax,LIPX,LIPY)
MID=np.array([1013,983,5192,5320,227,136,134,5063,291,294,7071,312,343,5072,5342,362,455,467,474,493,513,496,591,724,733,5162,5225,747])
def myat(P,cy):
    c=C[MID,1];i=np.argsort(c);return float(np.interp(cy,c[i],P[MID,1][i]))
class Warp:
    def __init__(s):s.ops=[]
    def field(s,disp,diag):s.ops.append(('F',disp,diag))
    def add(s,w,M,c,t=0):s.ops.append((w[:,None],np.asarray(M,float)*np.eye(3) if np.ndim(M)<2 else np.asarray(M),np.asarray(c,float),np.asarray(t,float)))
    def pt(s,V):
        for o in s.ops:
            if isinstance(o[0],str):V=V+o[1];continue
            w,M,c,t=o;V=V+w*((V-c)@(M-np.eye(3)).T+t)
        return V
    def d(s,D):
        for o in s.ops:
            if isinstance(o[0],str):D=D*o[2];continue
            w,M,c,t=o;D=D+w*(D@(M-np.eye(3)).T)
        return D
def handw(s):
    w=sum(WT[:,BI[b]] for b in BONES if b.endswith('_'+s) and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb'));return w
FING=('thumb','index','middle','ring','pinky')
def _cub(s):
    """joint cubes of the hand travel with the flesh: {bone or tip: vertex indices}"""
    d={}
    for f in FING:
        for m in(1,2,3):
            b=f'{f}_0{m}_{s}';d[b]=group(RIG[b]['head']['cube_name'])
        d[f'{f}_tip_{s}']=group(RIG[f'{f}_03_{s}']['tail']['cube_name'])
    return d
CUBS={s:_cub(s) for s in'lr'}
def handw_all(s):
    w=smooth(handw(s),4)
    for v in CUBS[s].values():w[v]=1
    return w
def refine_hands(V,cfg):
    """joints into the middle of the flesh, slimmer and slightly longer fingers with knuckles, narrower palm"""
    V=V.copy();n0=13380;slim=cfg.get('fingerSlim',.99);lon=cfg.get('fingerLong',1.07)
    for s in'lr':
        J=joints(V);T=tails(V);h=J['hand_'+s];pn=np.cross(J['index_01_'+s]-h,J['pinky_01_'+s]-h)*(-1 if s=='l' else 1);pn/=np.linalg.norm(pn);ax=J['middle_01_'+s]-h;Lp=np.linalg.norm(ax);ax/=Lp;y=np.cross(pn,ax);y/=np.linalg.norm(y)
        # palm: narrower and thinner, fading in from the wrist
        hw=np.clip(handw(s),0,1);hw[n0:]=0
        for v in CUBS[s].values():hw[v]=1
        thw=sum(WT[:,BI[f'thumb_0{m}_{s}']] for m in(1,2,3))
        d=V-h;u=d@ax;k=hw*ss(-.1*Lp,.55*Lp,u);V=V+k[:,None]*((d@y)[:,None]*y*(cfg.get('palmW',.93)-1)+(d@pn)[:,None]*pn*(.94-1));J=joints(V);T=tails(V)
        for f in FING:
            b=[f'{f}_0{m}_{s}' for m in(1,2,3)];w=np.clip(sum(WT[:,BI[x]] for x in b),0,1);w[n0:]=0;P=[J[x] for x in b]+[T[b[2]]];cen=[]
            for q in range(4):# centre of the flesh at every joint
                dr=(P[min(3,q+1)]-P[max(0,q-1)]);dr/=np.linalg.norm(dr);r_=V[:n0]-P[q];al=r_@dr;m=(np.abs(al)<.12*np.linalg.norm(P[3]-P[0])*.5)&(w[:n0]>.45)&(np.linalg.norm(r_,axis=1)<.45*np.linalg.norm(P[3]-P[0]));c=(V[:n0][m]).mean(0) if m.sum()>4 else P[q];c=c-dr*((c-P[q])@dr);cen.append(c)
            # knuckle row: keep mostly, only pull half way; other joints: flesh centre, a touch to the back
            N=[P[0]+(cen[0]-P[0])*(.35 if f!='thumb' else .5)]+[cen[q]-pn*.0008 for q in(1,2)]+[P[3]]
            for q,x in enumerate(b+[f'{f}_tip_{s}']):V[CUBS[s][x]]+=N[q]-P[q]
            A=np.array(N);seg=[A[q+1]-A[q] for q in range(3)];sl=[np.linalg.norm(z) for z in seg];tot=sum(sl)
            ix=np.where(w>.02)[0];X=V[ix];best=np.full(len(ix),9.);ap=np.zeros((len(ix),3));tt=np.zeros(len(ix))
            for q in range(3):
                t=np.clip(((X-A[q])@seg[q])/sl[q]**2,-.25 if q==0 else 0,1.3 if q==2 else 1);p=A[q]+t[:,None]*seg[q];dd=np.linalg.norm(X-p,axis=1);m=dd<best;best[m]=dd[m];ap[m]=p[m];tt[m]=(sum(sl[:q])+t[m]*sl[q])/tot
            jt=[sl[0]/tot,(sl[0]+sl[1])/tot];bump=sum(np.exp(-((tt-j)/.075)**2) for j in jt);sc=slim*(1-.055*(1-bump)*(tt<.92))+.03*bump+.07*ss(.60,.95,tt);wf=w[ix]*ss(-.02,.14,tt);X=X+(X-ap)*((sc-1)*wf)[:,None]
            di=A[3]-A[0];di/=np.linalg.norm(di);X=X+di*(((X-A[0])@di)*(lon-1)*wf)[:,None];V[ix]=X
            for q,x in enumerate(b+[f'{f}_tip_{s}']):V[CUBS[s][x]]+=di*((A[q]-A[0])@di)*(lon-1)
            if f!='thumb':# knuckle on the back of the hand
                g=np.exp(-(((V[:n0]-A[0])**2).sum(1))/(.0085*cfg['handScale'])**2)*(((V[:n0]-A[0])@pn)<0)*hw[:n0];V[:n0]-=pn*(g*.0016)[:,None]
    return V
def nails(o):
    """small curved plates on the back of every last phalanx: P,N,T,bone name, uv-less"""
    from mathutils.bvhtree import BVHTree;from mathutils import Vector
    V,J,T=o['V'],o['J'],o['T'];f=F[FG=='body'];out=[]
    for s in'lr':
        h=J['hand_'+s];pn0=np.cross(J['index_01_'+s]-h,J['pinky_01_'+s]-h)*(-1 if s=='l' else 1);pn0/=np.linalg.norm(pn0);None
        for q in FING:
            b=f'{q}_03_{s}';ff=f[WT[f][:,:,BI[b]].mean(1)>.25];bv=BVHTree.FromPolygons(V.tolist(),np.r_[ff[:,[0,1,2]],ff[:,[0,2,3]]].tolist());a,t=J[b],T[b];d=t-a;L=np.linalg.norm(d);d/=L;pn=pn0
            if q=='thumb':pn=pn0*.55+(J['pinky_01_'+s]-J['index_01_'+s])/np.linalg.norm(J['pinky_01_'+s]-J['index_01_'+s])*.8
            pn=pn-d*(pn@d);pn/=np.linalg.norm(pn);y=np.cross(d,pn);X=[];N=[];nu,nv=7,6
            r0=[]
            for sg in(1,-1):
                hh=bv.ray_cast(Vector(a+d*L*.72+y*sg*.03),Vector(-y*sg),.03);r0.append(.03-hh[3] if hh[0] is not None else .006)
            hwid=min(sum(r0)/2,.011)*.74
            ok=True
            for i in range(nu):
                u=i/(nu-1)*.94
                for j in range(nv):
                    v=j/(nv-1)*2-1;ww=hwid*(1-.16*(1-u)**2)*(1-.10*u*u);al=L*(.50+.50*u)-L*.10*(1-u)*v*v*0+L*.035*(v*v)*(1-2*u);org=a+d*al+y*v*ww-pn*.03;hh=bv.ray_cast(Vector(org),Vector(pn),.05)
                    p=np.array(hh[0]) if hh[0] is not None else (np.array(X[-nv])+d*L*.5/(nu-1) if len(X)>=nv else np.array(bv.find_nearest(Vector(a+d*al+y*v*ww*.8-pn*.004))[0]));X.append(p-pn*(.00055+.0003*(1-v*v))+0);N.append(-pn*np.sqrt(max(.15,1-v*v*.75))+y*v*.75)
            X=np.array(X);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);G=np.array([(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]);Tn=np.r_[G[:,[0,1,2]],G[:,[0,2,3]]];g=np.cross(X[Tn[:,1]]-X[Tn[:,0]],X[Tn[:,2]]-X[Tn[:,0]]);Tn=Tn if (g*N[Tn].mean(1)).sum()>0 else Tn[:,::-1]
            uu=np.repeat(np.linspace(0,1,nu),nv);out.append((X,N,Tn,b,uu))
    return out
def footw(s):return WT[:,BI['foot_'+s]]+WT[:,BI['ball_'+s]]
def levels(P):
    """front-view half widths of the bare face at a height, ears and neck excluded"""
    ok=(np.arange(len(P))<13380)&(EARS<.05)&(HW>.55)&(C[:,2]>.040)&(INM<.5)
    def f(y,h=.0045):m=ok&(np.abs(P[:,1]-y)<h);return np.abs(P[m,0]).max() if m.any() else np.nan
    return f
def measure(P,cfg):
    hl=hairY(0,cfg);b=myat(P,.7705);ch=P[747,1];L=b-ch;f=levels(P);n=P[312,1];m=myat(P,.6850);w=f(b-.30*L)
    return dict(L=L,crown=(P[881,1]-myat(P,hl))/L,fore=(myat(P,hl)-b)/L,eye=(b-(P[EYV[0],1].mean()+P[EYV[1],1].mean())/2)/L,nose=(b-n)/L,mouth=(b-m)/L,W=2*w/L,temple=f(b+.10*L)/w,jaw=f(m)/w,chin=f((m+ch)/2)/w,eyew=2*np.abs(P[EYV[0],0]-P[EYV[0],0].mean()).max()/(2*w),gap=(P[EYV[0],0].mean()-P[EYV[1],0].mean())/(2*w))
def fitface(P,cfg,W):
    """remap the head so that front-view proportions hit cfg['fit'] (measured on photos; unit = brow to chin)"""
    t=cfg['fit'];m=measure(P,cfg);b=myat(P,.7705);ch=P[747,1];L=b-ch;hl=myat(P,hairY(0,cfg));cr=P[881,1];n=P[312,1];mo=myat(P,.6850)
    g=lambda k:t.get(k,m[k]);yk=[ch-.05,ch-.022,ch,mo,n,b,hl,cr,cr+.03];top=b+g('fore')*L;c2=top+g('crown')*L;yt=[ch-.05,ch-.022,ch,b-g('mouth')*L,b-g('nose')*L,b,top,c2,c2+.03*(c2-top)/(cr-hl)]
    Y=PCH(yk,yt);dY=Y.derivative();y=np.clip(P[:,1],yk[0],yk[-1]);f=levels(P);wc=f(b-.30*L);T=g('W')*L/2
    # one linear height stretch so that levels are read after the vertical remap
    ys=[ch-.05,ch-.012,(mo+ch)/2,mo,b-.30*L,b+.10*L,hl,cr];ho=[1,1+(g('chin')*T/f((mo+ch)/2)-1)*.75,g('chin')*T/f((mo+ch)/2),g('jaw')*T/f(mo),T/wc,g('temple')*T/f(b+.10*L)];ho+=[ho[-1],ho[-1]*t.get('top',1.)]
    sx=PCH(ys,ho)(np.clip(P[:,1],ys[0],ys[-1]));hw=np.interp(P[:,1],np.linspace(ch-.05,cr,60),[max(.02,np.nan_to_num(f(q,.008),nan=.05)) for q in np.linspace(ch-.05,cr,60)]);G=.30+.70*ss(.10,.80,np.abs(P[:,0])/hw)
    hw_=np.clip(smooth(HW,6),0,1);kx=1+(sx-1)*G;disp=np.stack([P[:,0]*(kx-1),Y(y)-y,np.zeros(len(P))],1)
    # depth: rounder or flatter front plane, softer brow
    zf=t.get('depth',1.);disp[:,2]=(P[:,2]-.045)*(zf-1)*(C[:,2]>.0)*ss(.0,.06,P[:,2])
    dg=np.stack([kx,dY(y),np.ones(len(P))],1)
    for i,e in enumerate(EYV):# eyes move rigidly
        c=P[e].mean(0);sg=1 if i==0 else -1;sxe=float(PCH(ys,ho)(c[1]));Ge=.30+.70*ss(.10,.80,abs(c[0])/np.interp(c[1],np.linspace(ch-.05,cr,60),[max(.02,np.nan_to_num(f(q,.008),nan=.05)) for q in np.linspace(ch-.05,cr,60)]))
        de=np.array([c[0]*(sxe-1)*Ge+sg*t.get('gapAdd',0)*T,float(Y(c[1]))-c[1]-t.get('eyeDrop',0)*L,0]);l=np.unique(F[np.char.find(FG.astype(str),f'helper-{"lr"[i]}-eyelashes')>=0])
        w=1-ss(.017,.036,np.linalg.norm((C-EYC[i])*[.9,1.1,.7],axis=1));w[e]=1;w[EYV[1-i]]=0;w[l]=1;w=w*(np.sign(C[:,0])==sg)
        disp=disp*(1-w[:,None])+de*w[:,None];dg=dg*(1-w[:,None])+w[:,None]
    W.field(disp*hw_[:,None],1+(dg-1)*hw_[:,None])
def seal(o):
    """lips closed and resting: bring upper and lower rims together along the whole mouth"""
    V=o['V'];ax=np.abs(C[:,0]);dy=C[:,1]-lipline(ax);ok=(np.arange(len(V))<13380)&(C[:,2]>.1365)&(ax<.0245)&(INM<.99);xs=np.array([0,.005,.010,.0145,.0185,.0215]);U=[];Lw=[]
    for x in xs:
        n=ok&(np.abs(ax-x)<.0032);u=n&(dy>=0)&(dy<.0026);l=n&(dy<0)&(dy>-.0026);U.append(V[u,1].min() if u.any() else np.nan);Lw.append(V[l,1].max() if l.any() else np.nan)
    U,Lw=np.array(U),np.array(Lw);g=np.nan_to_num(U-Lw)+.0009;g=np.interp(ax,np.r_[xs,.0245],np.r_[g,0]);near=(HW>.5)*(C[:,2]>.118)*(np.arange(len(V))<13380);wu=np.exp(-(np.maximum(0,dy)/.0062)**2)*(dy>=0)*near;wl=np.exp(-(np.minimum(0,dy)/.0085)**2)*(dy<0)*near;fall=ss(.030,.021,ax)
    tuck=.0030*o['cfg']['headScale']*np.interp(ax,[0,.012,.018,.0225],[1,.85,.45,0]);V[:,1]-=(g*.42+.0002)*wu*fall;V[:,1]+=(g*.58+tuck)*wl*fall;V[:,2]+=.0019*o['cfg']['headScale']*np.interp(ax,[0,.012,.019,.0235],[1,.9,.45,0])*wl*fall;o['gapmm']=float(np.nan_to_num(U-Lw).max()*1000);return V
def build(cfg):
    L=macro(cfg['sex'],cfg['age'],cfg['muscle'],cfg['weight'],cfg.get('race','caucasian'),cfg.get('height',0))
    for n,w in cfg['face']:L+=lr(n[3:],w) if n.startswith('LR:') else [(n,w)]
    L.append((EX+'mouth-compression',cfg.get('mouthClose',.22)))
    eo=cfg.get('eyeOpen',.5);L+=lr('eyes/eye-height2-incr',eo)+lr('eyes/eye-height1-incr',eo*.7)+lr('eyes/eye-height3-incr',eo*.7)+[('expression/units/caucasian/eye-left-opened-up',.25*eo),('expression/units/caucasian/eye-right-opened-up',.25*eo)]
    B=apply(V0,L);W=Warp()
    # soften realistic anatomy into sculpted planes (keeps lids/lips/nostrils/ears crisp)
    keep=np.clip(np.exp(-((C[:,None]-np.array(EYC))**2).sum(2).min(1)/.017**2)+(LIPS>.3)+(INM>.3)+(EARS>.3)+(np.exp(-((C-[0,.708,.155])**2).sum(1)/.012**2)),0,1);keep=smooth(keep,2)
    soft=cfg.get('soften',.75)*(1-keep);soft[13380:]=0
    B=B+(smooth(B,10)-B)*soft[:,None]
    # eyes bigger
    for i,s in enumerate('lr'):
        c=B[EYV[i]].mean(0);r=np.linalg.norm((C-EYC[i])*[.85,1.05,.8],axis=1);w=1-pt.ss(.012,.066,r)**.85;w[EYV[i]]=1;w[EYV[1-i]]=0
        l=np.unique(F[np.char.find(FG.astype(str),f'helper-{s}-eyelashes')>=0]);w[l]=np.maximum(w[l],1);w*=HW>.3
        sx=1 if s=='l' else -1;W.add(w,np.diag([cfg['eyeScale']*.98,cfg['eyeScale']*cfg.get('eyeOpen',1.05),cfg['eyeScale']*.97]) if 0 else cfg['eyeScale'],c,[sx*cfg.get('eyeOut',.0008),cfg.get('eyeUp',0),-.0015])
    W.add(np.exp(-((C[:,1]-.7715)/.0085)**2-((np.abs(C[:,0])-.020)/.022)**2)*(C[:,2]>.09)*HW,1.0,[0,0,0],[0,-.0010*cfg.get('ridge',0),.0050*cfg.get('ridge',0)])
    V=W.pt(B)
    # lower the cranium a touch: cartoon-appeal proportion (bigger lower face, eyes near the middle)
    
    if 'fit' in cfg:
        mw=cfg['fit'].get('mouthW');nw=cfg['fit'].get('noseW',1)
        if mw:
            c0=np.array([0,V[455,1],V[455,2]]);W.add(np.exp(-(np.abs(C[:,0])/.034)**4-((C[:,1]-.686)/.015)**2)*(C[:,2]>.10)*HW,np.diag([mw,1,1]),c0)
        if nw!=1:W.add(np.exp(-(np.abs(C[:,0])/.022)**4-((C[:,1]-.722)/.020)**2)*(C[:,2]>.12)*HW,np.diag([nw,1,1]),[0,0,0])
        fitface(W.pt(B),cfg,W);o_m=measure(W.pt(B),cfg)
    else:
        o_m=None;k=pt.ss(.768,.80,C[:,1])*HW;yb=V[134,1];W.add(k,np.diag([1,cfg.get('cranium',.9),1]),[0,yb+.02,0])
    W.add(pt.ss(.13,.0,C[:,1])*(1-sum(handw(s) for s in'lr'))*(1-pt.ss(.25,.32,np.abs(C[:,0])*(C[:,1]>-.05))),np.diag([1,cfg.get('legLen',.88),1]),[0,.11,0])
    J=joints(W.pt(B));hw=smooth(HW,14);hw[LASH]=1;hw[13380:15128]=np.maximum(hw[13380:15128],HW[13380:15128])
    W.add(hw,cfg['headScale'],J['head']+[0,-.012,-.012],[0,cfg.get('neckLen',.0),.0])
    nk=smooth(WT[:,BI['neck_01']],6);W.add(nk,np.diag([cfg.get('neckW',1.0),1,cfg.get('neckW',1.0)]),J['neck_01']+[0,.04,.0])
    for s in'lr':
        W.add(handw_all(s),cfg['handScale']*cfg.get('handK',.90),J['hand_'+s]);W.add(smooth(footw(s),4),cfg.get('footScale',1.12),J['foot_'+s]+[0,-.05,0])
    V=refine_hands(arms_down(W.pt(B),np.radians(cfg.get('armDown',21))),cfg);y0=V[:13380,1].min();V[:,1]-=y0
    o=dict(meas=o_m,cfg=cfg,B=B,W=W,V=V,y0=y0,J=joints(V),T=tails(V))
    o['eye']=[V[e].mean(0) for e in EYV];o['eyeR']=np.linalg.norm(V[EYV[0]]-o['eye'][0],axis=1).mean()
    v_=o['V'].copy();seal(o);o['sealD']=o['V']-v_;o['shapes']=shapes(o);o['cal']=eyecal(o);return o
ARMV={}
for _s in 'lr':
    _w=sum(WT[:,BI[b]] for b in BONES if b.endswith('_'+_s) and b.split('_')[0] in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb'))
    for g_ in VG:
        if g_.startswith(f'joint-{_s}-') and (g_.split('-')[2] in('elbow','hand','finger')):_w[group(g_)]=1
    ARMV[_s]=_w
def arms_down(V,a):
    V=V.copy();J=joints(V)
    for s,sg in(('l',-1),('r',1)):
        w=smooth(ARMV[s],3);w[ARMV[s]>.999]=np.maximum(w[ARMV[s]>.999],.0);w[13380:15328]=ARMV[s][13380:15328];c=J['upperarm_'+s];ang=sg*a*w;d=V-c;x=d[:,0]*np.cos(ang)-d[:,1]*np.sin(ang);y=d[:,0]*np.sin(ang)+d[:,1]*np.cos(ang);V[:,0]=c[0]+x;V[:,1]=c[1]+y
    return V
def eyecal(o):
    """rest gaze/lid so that the upper lid covers the top of the iris and the lower lid just touches it"""
    from mathutils.bvhtree import BVHTree
    f=F[FG=='body'];f=f[HW[f].min(1)>.5];t=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]].tolist();e=o['eye'][0];R=o['eyeR'];ir=R*o['cfg'].get('iris',.5)
    def op(b):
        P=o['V']+b*o['shapes']['blinkL']+4*b*(1-b)*o['shapes']['midL'];bv=BVHTree.FromPolygons(P.tolist(),t);ys=np.linspace(-R,R,81);k=[]
        for y in ys:
            h=bv.ray_cast((e[0],e[1]+y,e[2]+.2),(0,0,-1),.3)[0];zb=e[2]+np.sqrt(max(0,R*R-y*y));k.append(h is None or h[2]<zb-.0005)
        k=np.array(k);i=40
        if not k.any():return 0,0
        if not k[i]:i=np.where(k)[0][np.argmin(abs(np.where(k)[0]-40))]
        a=b_=i
        while b_<80 and k[b_+1]:b_+=1
        while a>0 and k[a-1]:a-=1
        return ys[a],ys[b_]
    P=o['V'];bv=BVHTree.FromPolygons(P.tolist(),t);xs=np.linspace(-R*.98,R*.98,81);k=[]
    for x in xs:
        h=bv.ray_cast((e[0]+x,e[1]-.05*R,e[2]+.2),(0,0,-1),.3)[0];zb=e[2]+np.sqrt(max(0,R*R-x*x));k.append(h is None or h[2]<zb-.0005)
    k=np.array(k);a=b_=40
    if k[40]:
        while b_<80 and k[b_+1]:b_+=1
        while a>0 and k[a-1]:a-=1
    o['gazeX']=float(np.clip(np.arcsin((xs[a]+xs[b_])/2/R*.75),-.05,.20))
    lo,hi=op(0);cov=o['cfg'].get('lidCover',.72);yc=lo+.94*ir
    if hi<yc+cov*ir:yc=(lo+hi)/2+.11*ir
    b=0.
    for k in np.linspace(0,.45,19):
        if op(k)[1]<=yc+cov*ir:b=float(k);break
    o['gaze']=float(np.clip(np.arcsin(np.clip(-yc/R,-1,1)),-.10,.16));o['lid']=b;return lo/ir,hi/ir,yc/ir
EX='expression/units/caucasian/'
SH={'blinkL':[('eye-left-closure',1.0)],'blinkR':[('eye-right-closure',1.0)],
 'browUp':[('eyebrows-left-up',.9),('eyebrows-right-up',.9),('eyebrows-left-extern-up',.4),('eyebrows-right-extern-up',.4)],
 'browDown':[('eyebrows-left-down',1.35),('eyebrows-right-down',1.35)],
 'browSad':[('eyebrows-left-inner-up',1.75),('eyebrows-right-inner-up',1.75),('eyebrows-left-extern-up',-.5),('eyebrows-right-extern-up',-.5)],
 'smile':[('mouth-corner-puller',.95)],'frown':[('mouth-depression',.8)],'jaw':[('mouth-open',.85)],
 'AA':[('mouth-open',.55),('mouth-part-later',.25)],'EE':[('mouth-retraction',.55),('mouth-part-later',.75),('mouth-corner-puller',.15)],
 'OO':[('mouth-protusion',.75),('mouth-pursing',.35)],'MM':[('mouth-compression',.55)],'FV':[('mouth-part-later',.17)],'L':[('mouth-open',.33),('mouth-part-later',.25)],
 'squint':[('eye-left-slit',.5),('eye-right-slit',.5)],'wide':[('eye-left-opened-up',1.),('eye-right-opened-up',1.)],
 'sneer':[('nose-left-elevation',.8),('nose-right-elevation',.8),('mouth-upward-retraction',.25)],'stretch':[('mouth-retraction',.8),('neck-platysma',.5)]}
def lidfix(o,P):
    """push skin/lash vertices near the eyes outside the (slightly larger) eyeball sphere"""
    P=P.copy()
    for i,e in enumerate(o['eye']):
        d=P-e;r=np.linalg.norm(d,axis=1);R=o['eyeR'];near=(np.linalg.norm(C-EYC[i],axis=1)<.030)&(d[:,2]>R*.25);near[EYV[0]]=near[EYV[1]]=False
        m=near&(r<R*1.045);P[m]=e+d[m]/r[m,None]*(R*1.045)
    return P
def shapes(o):
    W=o['W'];V=o['V']=lidfix(o,o['V']);S={}
    tg=group('helper-tongue')
    for n,l in SH.items():
        d=sum(w*tgt(EX+u) for u,w in l)
        d=d*dict(AA=.86,EE=.62,OO=.86,L=.95).get(n,1.)
        if n=='FV':
            k=(LIPS>.05)|(np.exp(-((C-[0,.672,.15])**2/np.array([.022,.010,.02])**2).sum(1))>.2);k=np.exp(-((C-[0,.680,.15])**2/np.array([.017,.008,.03])**2).sum(1))*(C[:,1]<.692)*(HW>.5);k[13380:]=0;d=d+smooth(k,1)[:,None]*np.array([0,.0085,-.006])
        if n=='L':
            t=np.zeros(len(V0));t[tg]=pt.ss(.10,.13,C[tg,2]);d=d+t[:,None]*np.array([0,.012,.002])
        if n in('squint','smile'):
            for e in EYC:q=(C-e)/[.021,.0095,.02];q[:,1]+=1.05;d=d+(np.exp(-(q**2).sum(1))*HW*(C[:,1]<e[1]+.001))[:,None]*np.array([0,.0046,0])*(1 if n=='squint' else .55)
        if n=='smile':d=d+(np.exp(-(((np.abs(C[:,0])-.037)/.017)**2+((C[:,1]-.715)/.014)**2))*(C[:,2]>.06)*HW)[:,None]*np.array([0,.0045,.0035])
        d=W.d(d);P=lidfix(o,V+d);S[n]=P-V
    for n_,k_ in dict(jaw=1.,AA=1.,EE=1.,OO=.95,FV=.80,L=1.).items():S[n_]=S[n_]-o['sealD']*k_ # open shapes undo the resting lip seal
    if o['cfg'].get('wear'):d=W.d(sum(k_*tgt(n_) for n_,k_ in lr('cheek/cheek-volume-decr',.75)+lr('cheek/cheek-inner-decr',.35)+lr('eyes/eye-bag-incr',.5)));S['wear']=lidfix(o,V+d)-V
    for n_,k_ in(('smile',.84),('frown',.88),('sneer',.70)):S[n_]=S[n_]*(k_+(1-k_)*pt.ss(-.012,.012,C[:,0]))[:,None] # true faces are never symmetric
    x=C[:,0];l=pt.ss(-.010,.010,x)[:,None];S['browUpL']=S['browUp']*l;S['browUpR']=S.pop('browUp')*(1-l)
    for s in'LR':# mid-blink corrective so lids slide over the ball instead of cutting the chord
        b=S['blink'+s];P=lidfix(o,V+b*.5);S['mid'+s]=P-(V+b*.5)
    return S
# ---------------- skin mesh + uv -----------------
import scipy.sparse.csgraph as cg
def _isl():
    f=np.where(FG=='body')[0];ft=FT[f];n=len(VT);e=np.concatenate([ft[:,[0,1]],ft[:,[1,2]],ft[:,[2,3]],ft[:,[3,0]]]);A=sparse.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));return f,cg.connected_components(A,False)[1]
BF,ISL=_isl()
def skin_faces(cfg):
    i=ISL[FT[BF,0]];c=C[F[BF]].mean(1);ids={}
    for k in np.unique(i):
        v=c[i==k];ids[k]='head' if (i==k).sum()>2500 and v[:,1].mean()>.6 else 'body' if (i==k).sum()>3500 else 'mouth' if .65<v[:,1].mean()<.735 and abs(v[:,0].mean())<.01 else ('handL' if v[:,0].mean()>0 else 'handR') if abs(v[:,0].mean())>.3 else 'foot' if v[:,1].mean()<-.5 else 'sockL' if v[:,0].mean()>0 else 'sockR'
    nm=np.array([ids[k] for k in i]);keep=np.isin(nm,['head','mouth','handL','handR','sockL','sockR'])
    chest=(nm=='body')&(c[:,1]>cfg.get('chestY',.55))&(abs(c[:,0])<.13);arm=(nm=='body')&(abs(c[:,0])>.43)&(c[:,1]>.0)&(c[:,1]<.5)
    nm[chest]='chest';nm[arm]=np.where(c[arm,0]>0,'armL','armR');keep|=chest|arm
    return BF[keep],nm[keep]
RECT=dict(head=(.005,.005,.775,.995),handL=(.785,.80,.995,.995),handR=(.785,.595,.995,.79),mouth=(.785,.42,.995,.59),chest=(.785,.215,.995,.41),armL=(.785,.11,.885,.21),armR=(.895,.11,.995,.21),sockL=(.785,.005,.885,.10),sockR=(.895,.005,.995,.10))
def skin_mesh(cfg):
    fs,nm=skin_faces(cfg);uv=VT.copy();FT2=FT.copy();VT2=[VT];off=len(VT)
    for r in RECT:
        f=fs[nm==r]
        if len(f)==0:continue
        q,inv=np.unique(FT[f],return_inverse=True);u=VT[q];a=u.min(0);b=u.max(0);x0,y0,x1,y1=RECT[r];VT2.append((u-a)/(b-a)*[x1-x0,y1-y0]+[x0,y0]);FT2[f]=inv.reshape(-1,4)+off;off+=len(q)
    vi,uv,t=split(F[fs],FT2[fs],np.concatenate(VT2));return vi,uv,t
AZ=np.radians([0,20,38,52,63,74,86,97,112,135,180])
def hairY(a,cfg):
    r_=cfg.get('recede',0);H=np.array([.822+.030*r_,.821+.036*r_,.808+.034*r_,.795+.018*r_,.780,.742,.752,.757,.722,.688,.682])+np.array(cfg.get('hline',[0]*11));return np.interp(a,AZ,H)
def scalp(P,cfg):
    """signed amount above hairline in canonical space (m, >0 = hair)"""
    x,y,z=P[...,0],P[...,1],P[...,2];a=np.arctan2(np.abs(x),z-.045);r=cfg.get('recede',0)
    return y-hairY(a,cfg)+(np.asarray(z)>.16)*-1
def beardmask(P):
    x,y,z=np.abs(P[...,0]),P[...,1],P[...,2]
    top=np.interp(z,[.03,.055,.075,.10,.125,.14,.16],[.700,.722,.722,.702,.692,.688,.672]) # cheek line
    m=pt.ss(-.002,.015,top-y+.0022*np.sin(x*420+z*310))*pt.ss(.034,.05,z)*pt.ss(.628,.645,y);m=m*(1-np.exp(-((x/.021)**4+((y-.684)/.0085)**4))*(z>.12));return m
def browline(bx,cfg):return .7700+.0040*np.sin(np.minimum(1,bx*1.1)*2.5)*cfg.get('browArch',1.)-.0042*bx**2.2+cfg.get('browY',0)+cfg.get('browTilt',0)*(bx-.4)
def moumask(P):
    x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];c=.7015-.35*np.maximum(x-.012,0);return pt.ss(.0056,.0018,np.abs(y-c))*pt.ss(.0245,.011,x)*(z>.12)
def skin_texture(o,vi,uv,t,ao,n=2048):
    cfg=o['cfg'];sk=cfg['skin'];N=normals(o['V'],F);lap=smooth(o['V'],2)-o['V'];cav=(lap*N).sum(1)
    ok,(P,L,I,E,A,cv,No,Nl)=pt.raster(uv,t,n,[C[vi],LIPS[vi],INM[vi],EARS[vi],ao,cav[vi],N[vi],NAIL[vi]])
    L,I,E,A,cv,Nl=[a[...,0] for a in(L,I,E,A,cv,Nl)];x,y,z=P[...,0],P[...,1],P[...,2];ax=np.abs(x);g=lambda cx,cy,cz,r,s=1:np.exp(-(((ax-cx)**2+(s*(y-cy))**2+(z-cz)**2)/r**2))
    ao_=None;male=cfg['sex']>.5;old=max(0,(cfg['age']-.55)/.45);head=(y>.6)
    n1=pt.fbm(P,60,4,1);n2=pt.fbm(P,260,3,5);n3=pt.noise(P,1500,9);n4=pt.fbm(P,28,3,21)
    base=pt.lin(sk['base']);red=pt.lin(sk['blush']);M=np.ones(P.shape,np.float32)*base
    def bl(c,w):
        nonlocal M;w=np.clip(w,0,1)[...,None];M=M*(1-w)+np.asarray(c,np.float32)*w
    fr=(z>.06)
    bl(base*[1.03,1.02,.95],.5*pt.ss(.775,.80,y)*fr) # warmer forehead
    bl(red,sk.get('flush',.55)*.50*(g(.039,.718,.125,.027)*.95+g(0,.716,.165,.0145)*.7+g(0,.655,.145,.014)*.25)*(.85+.3*n1))
    bl(red,.38*E*(.5+n1)+.35*g(.022,.77,.14,.013)) # ears, brow ridge
    eye=[np.sqrt(((P-e)**2).sum(-1)) for e in EYC];ed=np.minimum(*eye)
    bl(base*[.82,.70,.68],sk.get('orbit',.26)*pt.ss(.027,.017,ed)*fr) # orbital warmth
    bl(base*[.62,.50,.52],(.16+.26*old)*sk.get('bag',1.)*np.exp(-(((ax-.029)/.016)**2+((y-.7355)/.005)**2))*fr) # bags
    bl((.45,.36,.34),male*.0*beardmask(P))
    if male and cfg.get('stubble',.3):bl(pt.lin((cfg.get('beard')or cfg['hair'])['color'])*(.62 if cfg.get('beard',{}).get('full',1) else 1)+(0 if cfg.get('beard',{}).get('full',1) else 1)*base*[.0,.0,.0],(.85 if (cfg.get('beard')and cfg['beard'].get('full',1)) else cfg.get('stubble',.3))*np.clip(beardmask(P)*(1-.35*pt.ss(.5,.0,beardmask(P)))+(.85 if cfg.get('beard') else .75)*moumask(P)*(1 if cfg.get('beard') or not cfg.get('noMou') else 0),0,1)*(.78+.30*n3)*(.9+.2*n2))
    # hands: knuckles / nails
    bl(red,.30*pt.ss(.56,.50,y)*(.2+n1))
    nl=np.zeros_like(x);Hk=np.zeros_like(x)
    for s in'lr':
        h_=CJ['hand_'+s];pc=np.cross(CJ['index_01_'+s]-h_,CJ['pinky_01_'+s]-h_)*(-1 if s=='l' else 1);pc/=np.linalg.norm(pc);side_=(x>.3 if s=='l' else x<-.3)
        if not side_.any():continue
        for f in FING:
            b=[f'{f}_0{m}_{s}' for m in(1,2,3)];A_=[CJ[q] for q in b]+[CT[b[2]]];pf=pc if f!='thumb' else pc*.55+(CJ['pinky_01_'+s]-CJ['index_01_'+s])/np.linalg.norm(CJ['pinky_01_'+s]-CJ['index_01_'+s])*.8
            for q in(0,1,2):
                d_=A_[q+1]-A_[q];d_=d_/np.linalg.norm(d_);v_=P-A_[q];al=v_@d_;R_=np.sqrt(np.maximum(0,(v_**2).sum(-1)-al**2));back=pt.ss(.0015,-.003,v_@pf);near=pt.ss(.017,.010,R_)*side_
                bl(red,.30*near*np.exp(-(al/.0075)**2)*back)
                if q:
                    for k_,am in((-.0021,.7),(0,1.),(.0022,.75)):ln_=np.exp(-((al-k_-.00025*np.sin(R_*900))/.00042)**2)*near*back;Hk-=ln_*am;bl(base*[.66,.50,.46],.34*am*ln_)
                    for k_ in(-.0008,.0012):ln_=np.exp(-((al-k_)/.0005)**2)*near*(1-back);Hk-=ln_*.8;bl(base*[.72,.52,.48],.38*ln_)
                if q==2:bl(red,.34*near*pt.ss(.006,.016,al))
            if f!='thumb':
                d_=A_[0]-h_;l_=np.linalg.norm(d_);d_=d_/l_;v_=P-h_;al=v_@d_;R_=np.sqrt(np.maximum(0,(v_**2).sum(-1)-al**2-(v_@pc)**2));Hk+=.55*np.exp(-(R_/.0016)**2)*pt.ss(.25,.55,al/l_)*pt.ss(1.0,.85,al/l_)*side_*(v_@pc<0)
    lip=pt.ss(.20,.85,L);lc=pt.lin(sk['lips']);yl=lipline(ax);up_=pt.ss(-.0004,.0008,y-yl);bl(lc,lip*sk.get('lipAmt',.75)*(.9+.2*n2)*(1-.12*(1-up_)));bl(lc*[.72,.66,.68],lip*up_*.55);bl(np.clip(lc*1.12+.03,0,1),.35*lip*np.exp(-((y-.6795)/.0022)**2-(x/.010)**2));bl(lc*[.42,.32,.34],.72*np.exp(-((y-yl+.0004)/.0011)**2)*pt.ss(.0255,.0195,ax)*(z>.12));bl(base*[.70,.55,.52],.35*np.exp(-(((ax-.0245)/.0028)**2+((y-.6835)/.0030)**2))*(z>.12))
    bl((.42,.13,.12),pt.ss(.4,.8,I)*(1-.6*lip)*.95*(ed>.03))
    M*=(1+.06*(n1-.5)+.07*(n2-.5)+.05*(n3-.5))[...,None]*(1+np.stack([.03*(n4-.5),-.01*(n4-.5),-.05*(n4-.5)],-1))
    fk=sk.get('freckles',0);s=pt.noise(P,520,31);bl(base*[.62,.45,.36],fk*pt.ss(.78,.86,s)*(g(.03,.722,.14,.03)+g(0,.735,.15,.02))) if fk else 0
    if old>0:sp=pt.fbm(P,170,2,41);bl(base*[.66,.52,.42],.5*old*pt.ss(.76,.82,sp)*(y>.785)+.25*old*pt.ss(.74,.82,sp)*pt.ss(.5,.4,y)+.12*old*pt.ss(.74,.82,sp)*(ed>.03)*head)
    # drawn wrinkles
    Hh=np.zeros_like(x);wr=cfg.get('wrinkles',old)
    for i,(yy,am) in enumerate([(.797,.8),(.807,1),(.8175,.7)]):
        c=yy+.0018*np.sin(ax*110+i)+.004*pt.ss(.02,.05,ax);Hh-=am*np.exp(-((y-c)/.0009)**2)*pt.ss(.047,.030,ax)*fr*pt.ss(.3,.55,pt.noise(P,90,60+i)+.18)
    for i in range(4):# crow's feet
        a=np.radians(-22+16*i);dx,dy=ax-.046,y-.7495;u=dx*np.cos(a)+dy*np.sin(a);v=-dx*np.sin(a)+dy*np.cos(a)+u*u*4*(i-1.5)*.3;Hh-=.8*np.exp(-(v/.00075)**2)*pt.ss(.0015,.004,u)*pt.ss(.017,.008,u)*fr
    for s in(-1,1):Hh-=.7*np.exp(-((x-s*.0055-.12*(y-.772))/.0009)**2)*pt.ss(.764,.769,y)*pt.ss(.786,.779,y)*fr # frown lines
    # folds from the nose wing to the mouth corner, and from the mouth corner to the chin
    fo=cfg.get('folds',0)
    if fo:
        fx=np.interp(y,[.655,.668,.682,.695,.708,.7185],[.0255,.0268,.0292,.0272,.0218,.0150]);fw=np.interp(y,[.652,.664,.676,.684,.705,.717,.7205],[0,.35,.45,.75,1,.8,0]);dd=ax-fx;Hh-=.85*fo*fw*np.exp(-(dd/.00115)**2)*fr;bl(base*[.60,.43,.40],.42*fo*fw*np.where(dd>0,np.exp(-(dd/.0030)**2),np.exp(-(dd/.0016)**2))*fr)
        bl(base*[.62,.46,.43],.40*fo*np.exp(-((y-.7385+.10*(ax-.028)+3.*(ax-.030)**2)/.0011)**2)*pt.ss(.016,.021,ax)*pt.ss(.043,.036,ax)*fr) # fold under the bag
    Hh*=wr*1.1;bl(base*[.52,.38,.36],np.clip(-Hh,0,1)*.20)
    if cfg.get('dirt'):# salt, oil and smoke: patches, never on lips, eyes or ears' inside
        dk=cfg['dirt'];q=pt.fbm(P,34,4,int(cfg.get('dirtSeed',91)));q2=pt.fbm(P,120,3,93);w=pt.ss(.40,.80,q)*(.75+.6*(q2-.4))*(1+.5*g(.045,.70,.10,.035)+.5*pt.ss(.785,.81,y)*fr);w*=(1-lip)*pt.ss(.008,.022,ed)*(1-pt.ss(.4,.8,I));bl(np.array([.20,.165,.14]),np.clip(dk*w*(.8+.4*n3)*1.1,0,.55))
    # cavity + AO
    cvt=np.clip(-cv*900,-1,1);bl(base*[.55,.38,.36],np.clip(cvt,0,1)*.0);M*=(1-.30*np.clip(cv*1100,0,1))[...,None]
    aow=.42+.58*np.clip(A,0,1);M*=(np.array([.66,.55,.52])+(1-np.array([.66,.55,.52]))*(aow[...,None]**.9))
    # lash line
    rim=np.exp(-((ed-0.0)/.001)**2)*0
    # scalp under hair + brows undercolour
    hc=pt.lin(cfg['hair']['color']);
    if cfg['hair'].get('style')!='bald':
        sc=scalp(P,cfg);az_=np.arctan2(ax,z-.045);nh=pt.noise(np.stack([az_*95,(y+.35*ax)*85,(x>0)*3.],-1),1.,51)*.6+pt.noise(np.stack([az_*230,(y+.35*ax)*120,(x>0)*3.],-1),1.,53)*.4;fe=cfg['hair'].get('feather',.012);w=pt.ss(-fe,.0015,sc-fe*1.1*(nh-.28))*head*(1-E)*(.72+.28*pt.ss(-.002,.006,sc))*(sc>-.03);
        if cfg['hair'].get('style')=='balding':w*=pt.ss(.806,.794,y)*pt.ss(.085,.07,z)
        if cfg['hair'].get('style')=='centrepart':w*=1-cfg['hair'].get('partv',.30)*np.exp(-(x/.0009)**4)*(z>-.03)*(y>.80)
        if cfg['hair'].get('style')=='fringe':w*=1-pt.ss(.070,.085,z)*pt.ss(.818,.806,y)
        bl(hc*.55,w*cfg['hair'].get('under',.92))
    bw=cfg.get('brow',1.);bc=pt.lin(cfg.get('browColor',cfg['hair']['color']));bs=(ax-.0125)/.0385;bx=np.clip(bs,0,1);by=browline(bx,cfg);hf=(.0043*(1-.10*bx)*(1-.62*bx**2.2))*(.75+.25*bw);bv=(y-by)/hf
    ang=np.radians(np.interp(bx,[0,.12,.35,.7,1],[70,48,22,-4,-20]));U_=(ax-.0125)*np.cos(ang)+(y-by)*np.sin(ang);W_=-(ax-.0125)*np.sin(ang)+(y-by)*np.cos(ang);st=pt.noise(np.stack([U_*150,W_*1500,(x>0)*7.],-1),1.,71)*.6+pt.noise(np.stack([U_*230,W_*2300,(x>0)*7.],-1),1.,73)*.4
    env=np.exp(-np.abs(bv)**2.6)*pt.ss(-.10,.16,bs+.05*(st-.5))*pt.ss(1.08,.80,bs)*fr*(z>.07);bl(bc,np.clip(env*(.58+.50*pt.ss(.36,.62,st)),0,1)*cfg.get('browAmt',.80))
    mp=cfg.get('mpaint')
    if mp:sm_=pt.noise(np.stack([ax*900,y*160,(x>0)*5.],-1),1.,81);e_=ax/.0225;cx_=np.interp(ax,[0,.004,.012,.0185,.0232],[.6968,.6972,.6952,.6912,.6866]);ht=np.interp(ax,[0,.0025,.006,.014,.0232],[.0003,.0011,.0018,.0014,.0005])*cfg.get('mpH',1);cx_=cx_-.0008*(cfg.get('mpH',1)-1);mm=np.exp(-np.abs((y-cx_-.0003*(sm_-.5))/ht)**2.2)*pt.ss(.0008,.0030,ax)*pt.ss(.0238,.0195,ax)*(z>.12);bl(pt.lin(mp),np.clip(mm*(.42+.34*sm_)*(1+.22*(cfg.get('mpH',1)-1)),0,.95))
    nz_=np.exp(-((ax-.0070)/.0062)**2-((y-.7070)/.0052)**2)*(z>.135)*pt.ss(.05,-.45,No[...,1]);M*=(1-.55*nz_)[...,None];A=np.clip(A,0,1)*(1-.93*np.clip(nz_*1.5,0,1))
    # height: pores, skin tooth, lip creases
    H=1.15*Hk+.50*pt.fbm(P,1100,2,77)*(1-lip)+.10*n2+Hh*1.6+lip*.6*pt.noise(P*[1,.12,.12],1500,88)
    rough=np.clip(.56-.10*g(0,.716,.165,.016)-.05*pt.ss(.78,.80,y)*fr-.10*lip-.24*nl-.2*pt.ss(.4,.8,I)+.10*(n2-.5)+.06*old+.36*pt.ss(.0,.008,scalp(P,cfg))*head,.2,.95)
    im=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8)
    return im(M),pt.normal_from_height(pt.ni.gaussian_filter(H,.8),2.2),im(np.stack([np.clip(np.maximum(A,.40*pt.ss(.4,.8,I)),0,1),rough,np.clip(1.1*(g(.040,.716,.12,.030)+g(0,.716,.165,.018)+.45*g(0,.655,.145,.016)+.35*g(0,.80,.13,.030)+.5*lip)*(.7+.6*n1),0,1)],-1))
def enc(a,q=92,size=None):
    i=Image.fromarray(a)
    if size:i=i.resize((size,size),Image.LANCZOS)
    b=io.BytesIO();i.convert('RGB').save(b,'JPEG',quality=q);return b.getvalue()
