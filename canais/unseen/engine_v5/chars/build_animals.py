#!/usr/bin/env python3
"""build_animals.py [vic bear dog fox] -> out/<id>.glb. Signed-distance sculpt -> marching cubes -> decimate; fur locks; eyelid and jaw bones."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from skimage import measure
import outfit as of,paint as pt,eyes as ey,blend,body as bd,hair as hr
from outfit import Out,T_tuft,T_piece,tube,cr
from glb import GLB
from build_char import pow_,OUT,vnorm
V=np.array
S={
'vic':dict(vox=.0036,grin=-.10,hip=(0,.172,-.120),mid=(0,.176,-.025),chest=(0,.172,.070),neck=(0,.203,.112),head=(0,.258,.148),r=(.062,.066,.065,.046),
  F=[(.038,.150,.078),(.043,.095,.058),(.040,.040,.080),(.040,.014,.098)],rF=(.034,.0255,.0180,.0195),H=[(.040,.156,-.112),(.053,.095,-.072),(.047,.052,-.138),(.047,.014,-.110)],rH=(.050,.034,.0180,.0205),
  tail=[(0,.190,-.170),(0,.192,-.212),(0,.186,-.255),(0,.178,-.298),(0,.173,-.340),(0,.173,-.378)],rT=(.0200,.0170),
  sk=(.0565,.0490,.0490),mz=(0,-.0165,.0395),mr=(.0245,.0175,.0190),ch=(.030,-.015,.018,.0255),ear=dict(p=(.0325,.034,-.004),h=.036,w=.0255,lean=.22,tip=.004),eye=(.0235,.0035,.0355,.0148),nose=(0,-.0065,.0590,.0052),
  iris=0x9c9a3a,slit=1,isz=.80,col='tabby',tufts=4200,tl=.0125,tw=.0052,tris=9500,whisk=1,k=.024),
'bear':dict(vox=.0165,grin=.26,brow=(.070,.078,.140,.027),hip=(0,1.00,-.66),mid=(0,1.05,-.12),chest=(0,1.06,.40),neck=(0,1.05,.86),head=(0,1.03,1.30),r=(.43,.42,.455,.275),hump=(0,1.33,.34,.215),
  F=[(.25,.88,.42),(.29,.54,.33),(.26,.21,.43),(.26,.080,.55)],rF=(.270,.185,.145,.160),H=[(.23,.86,-.62),(.29,.52,-.39),(.26,.25,-.69),(.26,.080,-.53)],rH=(.33,.215,.138,.160),
  tail=[(0,1.02,-1.04),(0,.96,-1.11),(0,.90,-1.15)],rT=(.075,.05),sk=(.166,.132,.225),mz=(0,-.030,.222),mr=(.086,.080,.150),ch=(.062,-.035,.03,.095),ear=dict(p=(.126,.092,-.095),h=.034,w=.040,lean=.42,tip=.034),eye=(.0760,.036,.163,.0245),nose=(0,.018,.355,.031),
  iris=0x120b08,slit=0,isz=.97,col='polar',tufts=6500,tl=.070,tw=.030,tris=9000,k=.15,claws=1),
'dog':dict(vox=.0105,hip=(0,.555,-.30),mid=(0,.560,-.06),chest=(0,.525,.19),neck=(0,.640,.345),head=(0,.765,.445),r=(.110,.112,.140,.088),
  F=[(.080,.46,.21),(.088,.30,.165),(.083,.115,.200),(.083,.030,.235)],rF=(.072,.046,.030,.036),H=[(.080,.50,-.30),(.100,.32,-.205),(.090,.165,-.360),(.090,.030,-.300)],rH=(.098,.060,.032,.038),
  tail=[(0,.60,-.400),(0,.675,-.440),(0,.745,-.420),(0,.775,-.350),(0,.755,-.285)],rT=(.042,.040),sk=(.080,.072,.085),mz=(0,-.028,.092),mr=(.038,.034,.064),ch=(.042,-.016,.022,.042),ear=dict(p=(.048,.064,-.018),h=.082,w=.036,lean=.12,tip=.004),eye=(.034,.012,.062,.0150),nose=(0,-.012,.153,.0125),
  iris=0x6fa3bd,slit=0,isz=.66,col='husky',tufts=3000,tl=.030,tw=.0125,tris=6500,k=.05),
'fox':dict(vox=.0058,hip=(0,.270,-.165),mid=(0,.278,-.03),chest=(0,.262,.100),neck=(0,.305,.172),head=(0,.362,.222),r=(.072,.074,.080,.055),
  F=[(.042,.225,.108),(.047,.150,.085),(.044,.056,.105),(.044,.014,.126)],rF=(.038,.026,.018,.020),H=[(.044,.240,-.160),(.056,.155,-.110),(.050,.080,-.190),(.050,.014,-.155)],rH=(.054,.034,.018,.021),
  tail=[(0,.29,-.225),(0,.285,-.290),(0,.255,-.350),(0,.215,-.400),(0,.180,-.440)],rT=(.044,.046),sk=(.050,.044,.050),mz=(0,-.016,.052),mr=(.021,.018,.036),ch=(.028,-.010,.012,.027),ear=dict(p=(.032,.036,-.008),h=.038,w=.022,lean=.2,tip=.006),eye=(.0215,.006,.0385,.0088),nose=(0,-.010,.0875,.0062),
  iris=0x6a4a24,slit=0,isz=.8,col='arctic',tufts=3000,tl=.026,tw=.0085,tris=6000,k=.028)}
_b=S['bear'];_q=1.15 # head 15% larger on a longer neck, lower shoulder hump
for _k in('sk','mz','mr','ch','eye','nose','brow'):_b[_k]=tuple(x*_q for x in _b[_k])
_b['ear']={k:(tuple(x*_q for x in v) if k=='p' else v*(_q if k in('h','w','tip') else 1)) for k,v in _b['ear'].items()}
_b['nose']=(0,.004,.392,.0345);_b['neck']=(0,1.06,.92);_b['head']=(0,1.045,1.40);_b['hump']=(0,1.27,.32,.200)
def cone(P,a,b,ra,rb):
    a,b=V(a,float),V(b,float);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)-(ra+(rb-ra)*t)
def ell(P,c,r):q=(P-V(c))/V(r);k=np.linalg.norm(q,axis=1);return (k-1)*min(r)*np.clip(k,.6,1.6)**.0
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def sdf(P,c):
    k=c['k'];hd=V(c['head']);m=lambda p:V(p)*[-1,1,1];r=c['r']
    d=cone(P,c['hip'],c['mid'],r[0],r[1]);d=smin(d,cone(P,c['mid'],c['chest'],r[1],r[2]),k);d=smin(d,cone(P,c['chest'],c['neck'],r[2]*.93,r[3]),k);d=smin(d,np.linalg.norm(P-V(c['hump'][:3]),axis=1)-c['hump'][3],k*1.6) if 'hump' in c else d;d=smin(d,cone(P,c['neck'],hd-[0,.0,c['sk'][2]*.25],r[3],c['sk'][0]*.80),k*.8)
    for L,R_ in((c['F'],c['rF']),(c['H'],c['rH'])):
        for f in(lambda p:V(p),m):
            q=[f(p) for p in L];e=cone(P,q[0],q[1],R_[0],R_[1]);e=smin(e,cone(P,q[1],q[2],R_[1]*.95,R_[2]),k*.35);e=smin(e,cone(P,q[2],q[3],R_[2],R_[3]*.9),k*.2);e=smin(e,ell(P,q[3]+[0,R_[3]*.0,R_[3]*.35],(R_[3]*1.12,R_[3]*.82,R_[3]*1.38)),k*.15);d=smin(d,e,k*.65)
    T_=c['tail'];n=len(T_)-1
    for i in range(n):d=smin(d,cone(P,T_[i],T_[i+1],c['rT'][0]+(c['rT'][1]-c['rT'][0])*i/n,c['rT'][0]+(c['rT'][1]-c['rT'][0])*(i+1)/n),k*(.5 if i==0 else .12))
    # head
    e=ell(P,hd,c['sk']);e=smin(e,ell(P,hd+c['mz'],c['mr']),k*.55);x,y,z,rr=c['ch']
    for s in(1,-1):
        e=smin(e,np.linalg.norm(P-(hd+[s*x,y,z]),axis=1)-rr,k*.45)
        E_=c['ear'];b=hd+V(E_['p'])*[s,1,1];t=b+V([s*E_['lean']*E_['h'],E_['h'],-.05*E_['h']]);dd=t-b;u=np.clip(((P-b)@dd)/(dd@dd),-.2,1);q=P-b-u[:,None]*dd;w=E_['w']*(1-u)+E_['tip'];ea=(np.sqrt((q[:,0]/1.)**2+(q[:,1]*.6)**2+(q[:,2]/.42)**2)-w)*.42
        hol=(np.sqrt((q[:,0])**2+((q[:,2]-E_['w']*.42)/.42)**2)-w*.78)*.42;ea=np.maximum(ea,-hol);e=smin(e,ea,k*.10)
        ex,ey_,ez,er=c['eye'];ec=hd+[s*ex,ey_,ez];e=smin(e,np.linalg.norm(P-ec,axis=1)-er*1.16,er*.5);e=np.maximum(e,-(np.linalg.norm((P-ec-[0,0,er*.55])*[1,1.12,.9],axis=1)-er*1.02)) # socket opening
    if 'brow' in c:
        for s in(1,-1):e=smin(e,ell(P,hd+V(c['brow'][:3])*[s,1,1],(c['brow'][3]*1.25,c['brow'][3]*.62,c['brow'][3]*1.1)),k*.10)
    # mouth groove
    mz=hd+c['mz'];g=np.sqrt((P[:,1]-(mz[1]-c['mr'][1]*.35)+np.abs(P[:,0])*c.get('grin',.25))**2+np.maximum(0,mz[2]-c['mr'][2]*.1-P[:,2])**2*4)-c['mr'][1]*.05;g=np.maximum(g,np.abs(P[:,0])-c['mr'][0]*.72);e=np.maximum(e,-np.maximum(g,-(P[:,2]-mz[2])+0*g));e2=np.sqrt((P[:,0])**2+np.maximum(0,np.abs(P[:,1]-(mz[1]+c['mr'][1]*.02))-c['mr'][1]*.30)**2)-c['mr'][1]*.030;e=np.maximum(e,-np.where(P[:,2]>mz[2],e2,1.))
    return smin(d,e,k*.55)
def colour(c,P,Nn,hd):
    n=pt.fbm(P[None]/c['sc'],7,4,2)[0];n2=pt.fbm(P[None]/c['sc'],26,3,5)[0];x,y,z=(P/c['sc']).T;L=lambda h:pt.lin(h);K=np.zeros_like(P);h=(P-hd)/c['sk'][0];mix=lambda a,b,w:a*(1-w[:,None])+b*w[:,None];up=Nn[:,1]
    if c['col']=='tabby':
        a,b,w=L(0xdba769),L(0x8f5226),L(0xf6ead6);inh=np.linalg.norm(h*[1,1,.8],axis=1)<1.35
        s=np.sin(z*27+np.sin(y*9)*1.5+(n-.5)*5);st=pt.ss(.0,.45,s)*pt.ss(-.35,.15,up+.55);leg=y<.55;s2=np.sin(y*42+(n-.5)*3);st=np.where(leg,pt.ss(.35,.9,s2)*.8,st);tl=z<-1.02;st=np.where(tl,pt.ss(.0,.4,np.sin(z*30)),st)
        hs=pt.ss(.25,.8,np.sin(h[:,0]*13+0*n))*pt.ss(.25,.55,h[:,1])*(h[:,2]>-.3);chk=pt.ss(.3,.8,np.sin(h[:,1]*11+np.abs(h[:,0])*4))*pt.ss(.55,.8,np.abs(h[:,0]))*(h[:,1]<.4);st=np.where(inh,np.maximum(hs,chk*.8),st);K=mix(a,b,st*.92)
        K=mix(K,w,np.clip(pt.ss(-.05,-.65,up)*(~leg)*.95+pt.ss(.25,.45,z)*pt.ss(1.45,1.2,y)*pt.ss(.0,.45,Nn[:,2])*.95,0,1)*(~inh));K=mix(K,w,inh*np.clip(np.exp(-((h[:,0]/.55)**2+((h[:,1]+.42)/.32)**2))*(h[:,2]>.35)*1.25+pt.ss(-.35,-.75,h[:,1])*.8,0,1));K=mix(K,w,leg*pt.ss(.10,.05,y)*.8);K=mix(K,L(0x4a2a18),pt.ss(-1.85,-2.05,z)*.9)
    if c['col']=='polar':
        K=mix(L(0xf1e8d4),L(0xd8c396),np.clip(.10+.80*pt.ss(.36,.68,n)*.75+pt.ss(.05,-.8,up)*.45+pt.ss(.62,.20,y)*.35,0,1));K=mix(K,L(0xb39a6c),np.clip(pt.ss(.22,.02,y)*.5+pt.ss(.60,.80,n2)*.10,0,1))
        tl_=np.exp(-((np.abs(h[:,0])-np.interp(h[:,2],[.9,1.9],[.40,.20]))/.055)**2)*pt.ss(.85,1.0,h[:,2])*pt.ss(1.8,1.3,h[:,2])*np.exp(-((h[:,1]-np.interp(h[:,2],[.9,1.9],[.17,.10]))/.10)**2);K=mix(K,L(0x5a4c3e),np.clip(tl_*.75,0,1));fz=pt.ss(1.15,2.5,h[:,2]);K=mix(K,L(0xc7b48e),np.clip(fz*.75,0,1));K=mix(K,L(0x3a322c),pt.ss(1.95,2.25,h[:,2])*.60)
    if c['col']=='husky':d,w=L(0x3c3a3c),L(0xe6e0d6);t=pt.ss(-.10,.35,up+.35*(n-.5)*2+.25*(y-.95)*3);K=mix(w,d,t);inh=np.linalg.norm(h*[1,1,.7],axis=1)<1.5;mk=np.clip(np.exp(-((h[:,0]/.62)**2+((h[:,1]+.35)/.55)**2))*(h[:,2]>.2)*1.5+np.exp(-(((np.abs(h[:,0])-.42)/.16)**2+((h[:,1]-.52)/.14)**2))*(h[:,2]>0),0,1);K=np.where(inh[:,None],mix(d*1.15,w,mk),K);K=mix(K,w,pt.ss(.55,.4,y)*.9)
    if c['col']=='arctic':K=mix(L(0xf2efe8),L(0xcfd3d6),np.clip(pt.ss(.35,.7,n)*.4+pt.ss(0,-.8,up)*.4,0,1))
    return np.clip(K*(.88+.26*n2)[:,None],0,1)
def build(i):
    c=dict(S[i]);sc=c['hip'][1];c['sc']=sc;hd=V(c['head'],float);T_=c['tail'];ext=max(c['r'])*1.25;tl=min(p[2] for p in T_)-c['rT'][1]*1.6;top=max(hd[1]+c['sk'][1]+c['ear']['h']*1.5,max(p[1] for p in T_)+c['rT'][1]*1.5,c['mid'][1]+ext);fz=hd[2]+c['mz'][2]+c['mr'][2]*1.6;vx=c['vox']
    X=np.arange(0-2*vx,max(ext,.32*sc)+3*vx,vx);Y=np.arange(-3*vx,top+3*vx,vx);Z=np.arange(tl-3*vx,fz+3*vx,vx);G=np.stack(np.meshgrid(X,Y,Z,indexing='ij'),-1);d=np.concatenate([sdf(q,c) for q in np.array_split(G.reshape(-1,3),24)]).reshape(G.shape[:3])
    d=np.concatenate([d[:1:-1],d[2:]],0);v,f,_,_=measure.marching_cubes(d,0,spacing=(vx,)*3);v+=[-X[-1],Y[0],Z[0]];print(i,'mc',len(f),G.shape)
    import scipy.sparse as sp_;from scipy.sparse.csgraph import connected_components as cc_
    lb=cc_(sp_.coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(len(v),)*2),directed=False)[1];big=np.bincount(lb[f[:,0]]).argmax();f=f[lb[f[:,0]]==big];uq,iv=np.unique(f,return_inverse=True);v=v[uq];f=iv.reshape(-1,3) # no loose slivers
    f=f[:,::-1] if np.sum(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])*(v[f].mean(1)-v.mean(0)))<0 else f
    # keep the face dense: cheap importance by decimating body harder
    hm=np.linalg.norm((v-hd)/c['sk'][0],axis=1);from qem import simplify
    P,T=of.decimate(v,f,40000) if len(f)>60000 else (v,f);hm=np.linalg.norm((P-hd-[0,0,c['mz'][2]*.4])/c['sk'][0],axis=1);T=simplify(P,T,c['tris'],1+(10*(P[:,1]<.2*sc)*(i=='bear'))+14*pt.ss(2.0,1.1,hm)+40*np.max([np.exp(-(np.linalg.norm(P-(hd+V(c['eye'][:3])*[s,1,1]),axis=1)/(c['eye'][3]*1.7))**4) for s in(1,-1)],0)+3*(P[:,1]<.18*sc));u,iv=np.unique(T,return_inverse=True);P=P[u];T=iv.reshape(-1,3)
    h=vx*.8;N=np.stack([sdf(P+e,c)-sdf(P-e,c) for e in np.eye(3)*h],1);N/=np.linalg.norm(N,axis=1,keepdims=True)
    # skeleton
    J={'root':(None,V([0,0,0.])),'pelvis':('root',V(c['hip'],float)),'spine':('pelvis',V(c['mid'],float)),'chest':('spine',V(c['chest'],float)*.65+V(c['mid'])*.35),'neck':('chest',V(c['chest'])*.35+V(c['neck'])*.65),'head':('neck',hd-[0,c['sk'][1]*.25,c['sk'][2]*.55]),'jaw':('head',hd+V([0,-.35*c['sk'][1],.15*c['sk'][2]]))}
    seg={'pelvis':(c['hip'],c['mid'],c['r'][0]),'spine':(V(c['mid'])*.6+V(c['hip'])*.4,V(c['mid'])*.6+V(c['chest'])*.4,c['r'][1]),'chest':(V(c['chest'])*.5+V(c['mid'])*.5,c['chest'],c['r'][2]),'neck':(c['chest'],V(c['neck'])*.6+hd*.4,c['r'][3]),'head':(hd-[0,0,c['sk'][2]*.4],hd+c['mz'],c['sk'][0])}
    for sd,s in(('l',1),('r',-1)):
        for q,nm,R_ in(('F',('fa','fb','fc'),c['rF']),('H',('ha','hb','hc'),c['rH'])):
            L=[V(p)*[s,1,1] for p in c[q]];pr='chest' if q=='F' else 'pelvis'
            for m,n_ in enumerate(nm):J[n_+sd]=(pr if m==0 else nm[m-1]+sd,L[m]);seg[n_+sd]=(L[m],L[m+1]+([0,0,R_[3]] if m==2 else 0),(R_[m]+R_[m+1])/2)
            J[nm[2]+'t'+sd]=(nm[2]+sd,L[3])
        E_=c['ear'];b=hd+V(E_['p'])*[s,1,1];J['ear'+sd]=('head',b);seg['ear'+sd]=(b+[0,E_['h']*.25,0],b+[s*E_['lean']*E_['h'],E_['h'],0],E_['w']*.8);ec=hd+V(c['eye'][:3])*[s,1,1];J['eye'+sd]=('head',ec);J['lid'+sd]=('head',ec)
    for m in range(len(T_)-1):J[f't{m}']=('pelvis' if m==0 else f't{m-1}',V(T_[m],float));seg[f't{m}']=(T_[m],T_[m+1],c['rT'][0]*1.05)
    names=list(J);nb=len(names)
    def wts(P):
        W=np.zeros((len(P),nb))
        for n_,(a,b,r) in seg.items():
            dd=np.maximum(cone(P,a,b,0,0)/r,.25);W[:,names.index(n_)]=dd**-5.
            s=n_[-1];
            if n_[:2] in('fa','fb','fc','ha','hb','hc','ea') and s in'lr':W[:,names.index(n_)]*=pt.ss(-.10,.12,P[:,0]*(1 if s=='l' else -1)/c['r'][0])
        i=np.argsort(-W,1)[:,4:];np.put_along_axis(W,i,0,1);return W/W.sum(1,keepdims=True)
    W=wts(P);jw=(P[:,1]<hd[1]+c['mz'][1]-c['mr'][1]*.35-np.abs(P[:,0])*c.get('grin',.25))&(P[:,2]>hd[2]+c['sk'][2]*.35)&(P[:,1]>hd[1]-c['sk'][1]*1.6);w=jw*pt.ss(hd[2]+c['sk'][2]*.3,hd[2]+c['sk'][2]*.8,P[:,2]);W*=(1-w)[:,None];W[:,names.index('jaw')]+=w
    K=colour(c,P,N,hd);E_=c['ear']
    for s in(1,-1):
        b=hd+V(E_['p'])*[s,1,1];q=P-b;m=(np.abs(q[:,0])<E_['w']*.75)&(q[:,1]>E_['h']*.05)&(q[:,1]<E_['h']*.85)&(N[:,2]>.35)&(q[:,2]>-E_['w']*.6)&(q[:,2]<E_['w']*.6);K[m]=K[m]*.35+pt.lin(0xd9a08c if i!='bear' else 0x8a7462)*.65
        ec=hd+V(c['eye'][:3])*[s,1,1];r=np.linalg.norm(P-ec,axis=1)/c['eye'][3];K*=(1-.80*pt.ss(1.26,1.10,r))[:,None]
        if i=='bear':K*=(1-.62*np.exp(-((np.linalg.norm((P-ec)*[1,1.25,1],axis=1)/c['eye'][3]-1.)/.75)**2))[:,None]*np.where(((P[:,1]>ec[1]+c['eye'][3]*.8)&(r<3.2)),.86,1.)[:,None]
    mzc=hd+c['mz'];gy=P[:,1]-(mzc[1]-c['mr'][1]*.35)+np.abs(P[:,0])*c.get('grin',.25);m=(np.abs(gy)<c['mr'][1]*.10)&(P[:,2]>mzc[2])&(np.abs(P[:,0])<c['mr'][0]*.72);K[m]*=.45
    if i=='bear':# toes and black lips
        for q in('F','H'):
            for sg in(1,-1):
                p0=V(c[q][3])*[sg,1,1];d_=P-p0;m=(d_[:,2]>.10)&(d_[:,1]<.10)&(np.abs(d_[:,0])<.19)&(np.abs(d_[:,2])<.35);K[m]*=(1-.55*pt.ss(.55,.95,np.cos((d_[m,0]/.0525+1)*np.pi))*pt.ss(.10,.17,d_[m,2]))[:,None]
    A=blend.ao(dict(b=(P,T)),dist=.35*sc,samples=48)['b'];K*=(.42+.58*np.clip(A,0,1))[:,None]
    s=type('o',(),{})();s.out=Out();s.cfg={};s.nb=nb;zz=[c['hip'][2],c['mid'][2],c['chest'][2],c['neck'][2],hd[2]];yc=np.interp(P[:,2],zz,[c['hip'][1],c['mid'][1],c['chest'][1],c['neck'][1],hd[1]])-c['r'][0]*.12;U=np.c_[np.abs(np.arctan2(P[:,0],P[:,1]-yc))*np.maximum(c['r'][3],np.hypot(P[:,0],P[:,1]-yc)*.6+c['r'][0]*.35),P[:,2]]/sc*.34;lg_=(P[T][:,:,1]<.50*sc).all(1)&(P[T][:,:,2]>T_[0][2]).all(1)
    q=P[:,2]-np.where(P[:,2]>c['mid'][2],np.interp(P[:,1],[c['F'][3][1],c['F'][2][1],c['F'][1][1]],[c['F'][3][2],c['F'][2][2],c['F'][1][2]]),np.interp(P[:,1],[c['H'][3][1],c['H'][2][1],c['H'][1][1]],[c['H'][3][2],c['H'][2][2],c['H'][1][2]]));xl=np.abs(P[:,0])-c['F'][2][0];UL=np.c_[np.abs(np.arctan2(xl,q))*c['rF'][2]*1.1,P[:,1]]/sc*.34
    for sel,uu in((~lg_,U),(lg_,UL)):
        uq,iv=np.unique(T[sel],return_inverse=True);s.out.add(P[uq],iv.reshape(-1,3),W[uq],K[uq],0,N=N[uq],uv=uu[uq])
    # nose, claws, whiskers
    nz=hd+V(c['nose'][:3]);r=c['nose'][3];Q=[];NN=[]
    for a in np.linspace(0,np.pi,7):
        for b in np.linspace(0,2*np.pi,11):q=V([np.sin(a)*np.cos(b)*1.25,np.cos(a)*.85*(1-.25*(np.cos(a)<0)*abs(np.cos(b))),np.sin(a)*np.sin(b)*.8]);Q.append(nz+q*r);NN.append(q)
    wh=np.zeros(nb);wh[names.index('head')]=1;T_piece(s,Q,np.tile(wh,(77,1)),{'vic':0xc97a68}.get(i,0x15110f),7,11,.75,NN,uvs=0)
    if c.get('claws'):
        for n_,L in(('fc',c['F']),('hc',c['H'])):
            for sd,sg in(('l',1),('r',-1)):
                w=np.zeros(nb);w[names.index(n_+sd)]=1
                for a in np.linspace(-1,1,5):p=V(L[3])*[sg,1,1]+[a*.105,-.030,.250-.035*a*a];tube(s,[p,p+[a*.006,-.006,.024],p+[a*.008,-.026,.040]],.0075,0x3a322b,w,.45,5)
    r_=np.random.default_rng(3)
    if c.get('whisk'):
        for sg in(1,-1):
            for a in range(5):p=hd+V(c['mz'])+V([sg*.017,.002-.004*a*.6,.010-.003*a]);d_=V([sg*.052,.006-.006*a,-.004-.006*a]);tube(s,cr([p,p+d_*.5+[0,.003,0],p+d_+[0,-.004,0]],6),.00035,0xf5efe4,wh,.1,3)
    # coat: overlapping locks of short hair laid along the growth direction; colour and normal come from the skin below,
    # so only their silhouette, fine strand contrast and lighter tips are seen
    ar=np.linalg.norm(np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1);c0=P[T].mean(1);nT_=N[T].mean(1);hr_=np.linalg.norm((c0-hd)/c['sk'][0],axis=1);face=(c0[:,2]>hd[2]-c['sk'][2]*.10)&(hr_<3.6);earz=(c0[:,1]>hd[1]+E_['p'][1]*.92)&(np.abs(c0[:,2]-hd[2])<c['sk'][2]);prob=ar*np.where(face|earz,0,1)*np.where(c0[:,1]<.09*sc,.0,1)*np.where(c0[:,1]<.5*sc,.75,1)
    T0=V(T_[0],float);td=[V(T_[q+1],float)-V(T_[q],float) for q in range(len(T_)-1)]
    for j in r_.choice(len(T),c['tufts'],p=prob/prob.sum()):
        b=r_.dirichlet([1,1,1]);p=b@P[T[j]];n=b@N[T[j]];n/=np.linalg.norm(n);y=p[1]/sc
        if p[2]<T0[2]:q=int(np.argmin([np.linalg.norm(p-V(T_[z_])) for z_ in range(len(td))]));g_=td[q]/np.linalg.norm(td[q])
        elif np.linalg.norm(p-hd)<c['sk'][2]*1.5:g_=p-(hd+c['mz']);g_=g_/np.linalg.norm(g_)
        else:lg=pt.ss(.62,.38,y);g_=V([.10*np.sign(p[0]),-.42,-1.])*(1-lg)+V([0,-1.,-.22])*lg
        g_=g_+V([np.sin(p[2]*9/sc+p[1]*5/sc),np.sin(p[0]*11/sc+1),np.cos(p[1]*8/sc)])*.16;t_=g_-n*(g_@n);t_/=np.linalg.norm(t_)+1e-9
        belly=pt.ss(-.25,-.8,n[1])*(y>.45);rear=pt.ss(-.2,-.8,n[2])*(y<.8)*(y>.12);Lk=c['tl']*r_.uniform(.75,1.2)*(1+.9*belly+.55*rear)*(1.35 if p[2]<T0[2] and i!='bear' else 1)*(.62 if np.linalg.norm(p-hd)<c['sk'][2]*1.7 else 1)*(.72 if y<.35 else 1)
        kc=np.clip(b@K[T[j]]*r_.uniform(.94,1.05),0,1);of.T_card(s,p-n*Lk*.05,t_+n*(.13+.10*belly),Lk,c['tw']*r_.uniform(.8,1.2),kc,np.clip(kc*1.07,0,1),b@W[T[j]],.10,n,1,None,int(r_.integers(0,3)),(.97,1.03));s.out.N[-1][:]=n;s.out.K[-1][:,3]=.995
    o=s.out.done();g=GLB();pos={n_:J[n_][1] for n_ in names};g.skin(names,{n_:J[n_][0] for n_ in names},pos)
    a,b=of.weave('fur');ct=g.image(bd.enc(a,88),'image/jpeg');cn=g.image(bd.enc(b,88),'image/jpeg');mcl=g.material('cloth',ct,None,cn,.9,double=True);k=o['K'].copy();k[:,:3]=pow_(k[:,:3]);g.mesh('fur',o['P'],o['N'],o['UV'],o['T'],mcl,o['W'],None,color=k)
    # eyes + lids
    er=c['eye'][3];EP,EN,EU,ET=ey.eyeball(er,m=18);tx=ey.iris_tex(c['iris'],1024,c['isz'])
    if c['slit']:# vertical pupil
        n=1024;y,x=np.mgrid[0:n,0:n];x=(x+.5)/n-.5;y=.5-(y+.5)/n;q=np.hypot(x,y)/.5*np.pi*.62/np.arcsin(c['isz']);rnd=pt.ss(.50,.42,q);base=pt.lin(c['iris'])*(.75+.5*pt.fbm(np.stack([np.arctan2(y,x)*4,q*2,q*0],-1),4,3,3))[...,None];im=tx/255.;im=im*(1-rnd[...,None])+base*1.15*rnd[...,None];u=np.arcsin(c['isz'])/(np.pi*.62)*.5;sl=pt.ss(1.08,.92,np.sqrt((x/(u*.26))**2+(y/(u*.80))**2));im=im*(1-sl[...,None])+.01*sl[...,None];tx=(np.clip(im,0,1)*255).astype(np.uint8)
    if i=='bear':tx=(tx*np.array([.30,.27,.25])).astype(np.uint8)
    me=g.material('eye',g.image(bd.enc(tx,92,256),'image/jpeg'),rough=.12);Q=[];W2=[];Lp=[];Ln=[];Lk=[];Lw=[];Lt=[];n0=0
    for sd,s_ in(('l',1),('r',-1)):
        ec=J['eye'+sd][1];Q.append(EP+ec);w=np.zeros((len(EP),nb));w[:,names.index('eye'+sd)]=1;W2.append(w)
        near=np.argsort(np.linalg.norm(P-(ec+[0,er*2.0,0]),axis=1))[:12];kc=np.clip(K[near].mean(0)*1.1,0,1);nl_=np.argsort(np.linalg.norm(P-(ec-[0,er*2.3,0]),axis=1))[:12];kl=np.clip(K[nl_].mean(0)*1.05,0,1);m,nn=13,11 # lid shell: quarter sphere parked above the eye, rotates down
        for a_ in range(nn):
            th=np.pi*.5*(-.62+1.62*a_/(nn-1))
            for b_ in range(m):ph=np.pi*(b_/(m-1));q=V([np.cos(ph)*1.,np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th)]);Lp.append(ec+q*er*1.075);Ln.append(q);Lk.append(kc*(1 if a_<nn-1 else .35));w=np.zeros(nb);w[names.index('lid'+sd)]=1;Lw.append(w)
        Lt.append(of.grid(nn,m)+n0);n0+=nn*m
        nl=6 # fixed lower lid: meets the upper one in a soft line, gives the open eye an almond shape
        for a_ in range(nl):
            th=np.pi*.5+np.radians(np.interp(a_,[0,nl-1],[c.get('lower',27),112]))
            for b_ in range(m):ph=np.pi*(b_/(m-1));q=V([np.cos(ph),np.sin(ph)*np.cos(th)-.10*abs(np.cos(ph))**2*(a_==0),np.sin(ph)*np.sin(th)]);Lp.append(ec+q*er*1.055);Ln.append(q);Lk.append(kl*(1 if a_ else .42));w=np.zeros(nb);w[names.index('head')]=1;Lw.append(w)
        Lt.append(of.grid(nl,m)+n0);n0+=nl*m
    E2=np.concatenate(Q);g.mesh('eyes',E2,np.r_[EN,EN],np.r_[EU,EU],np.r_[ET,ET+len(EP)],me,np.concatenate(W2))
    Lp,Ln=V(Lp),V(Ln);Lq=np.concatenate(Lt);LT=np.r_[Lq[:,[0,1,2]],Lq[:,[0,2,3]]];gg=np.cross(Lp[LT[:,1]]-Lp[LT[:,0]],Lp[LT[:,2]]-Lp[LT[:,0]]);LT=LT if (gg*Ln[LT].mean(1)).sum()>0 else LT[:,::-1];g.mesh('lids',Lp,Ln,Lp[:,:2]/sc*1.1,LT,mcl,V(Lw),None,color=np.c_[pow_(V(Lk)),np.zeros(len(Lk))])
    g.save(f'{OUT}/{i}.glb',dict(id=i,kind='animal',sc=float(sc),height=float(P[:,1].max()),nT=len(T_)-1,rP=float(c['rF'][3]*.8)));print(i,'tris',len(o['T'])+2*len(ET)+len(LT),os.path.getsize(f'{OUT}/{i}.glb')//1024,'KB')
if __name__=='__main__':
    for i in [a for a in sys.argv[1:] if not a.startswith('--')] or list(S):build(i)
