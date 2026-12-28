# Minimal GLB writer: joints have identity rest rotation (world-aligned axes) which keeps the runtime maths trivial.
import numpy as np,json,struct
class GLB:
    def __init__(s):
        s.b=bytearray();s.j=dict(asset=dict(version='2.0',generator='build_char.py'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],skins=[])
    def view(s,raw,target=None):
        while len(s.b)%4:s.b.append(0)
        v=dict(buffer=0,byteOffset=len(s.b),byteLength=len(raw));
        if target:v['target']=target
        s.b+=raw;s.j['bufferViews'].append(v);return len(s.j['bufferViews'])-1
    def acc(s,a,typ,ct,target=None,mm=False,norm=False):
        d={5126:np.float32,5123:np.uint16,5125:np.uint32,5121:np.uint8,5122:np.int16,5120:np.int8}[ct];a=np.ascontiguousarray(a,dtype=d)
        o=dict(bufferView=s.view(a.tobytes(),target),componentType=ct,count=len(a),type=typ)
        if mm:o['min']=np.atleast_1d(a.min(0)).tolist();o['max']=np.atleast_1d(a.max(0)).tolist()
        if norm:o['normalized']=True
        s.j['accessors'].append(o);return len(s.j['accessors'])-1
    def image(s,raw,mime):
        s.j['images'].append(dict(bufferView=s.view(raw),mimeType=mime));s.j['textures'].append(dict(sampler=0,source=len(s.j['images'])-1));return len(s.j['textures'])-1
    def material(s,name,color=None,mr=None,normal=None,rough=.8,metal=0,base=(1,1,1,1),double=False):
        p=dict(baseColorFactor=list(base),roughnessFactor=rough,metallicFactor=metal)
        if color is not None:p['baseColorTexture']=dict(index=color)
        if mr is not None:p['metallicRoughnessTexture']=dict(index=mr)
        m=dict(name=name,pbrMetallicRoughness=p,doubleSided=double)
        if normal is not None:m['normalTexture']=dict(index=normal)
        s.j['materials'].append(m);return len(s.j['materials'])-1
    def node(s,**k):s.j['nodes'].append(k);return len(s.j['nodes'])-1
    def skin(s,names,parents,pos):
        ix={}
        for n in names:
            p=pos[n]-(pos[parents[n]] if parents[n] else 0);ix[n]=s.node(name=n,translation=[float(x) for x in p])
        for n in names:
            if parents[n]:s.j['nodes'][ix[parents[n]]].setdefault('children',[]).append(ix[n])
            else:s.j['scenes'][0]['nodes'].append(ix[n])
        ib=np.tile(np.eye(4),(len(names),1,1))
        for i,n in enumerate(names):ib[i,3,:3]=-pos[n] # column-major
        s.j['skins'].append(dict(joints=[ix[n] for n in names],inverseBindMatrices=s.acc(ib.reshape(-1,16),'MAT4',5126)));s.bone=ix;return 0
    def mesh(s,name,P,N,UV,TRI,mat,WT=None,morph=None,color=None,extra=None,attrs=None):
        """WT: (n,bones) dense; morph: {name:(dP,dN)}"""
        at=dict(POSITION=s.acc(P,'VEC3',5126,34962,True),NORMAL=s.acc(N,'VEC3',5126,34962),TEXCOORD_0=s.acc(np.c_[UV[:,0],1-UV[:,1]],'VEC2',5126,34962))
        for k,a in (attrs or {}).items():at[k]=s.acc(np.asarray(a,np.float32),'SCALAR' if np.ndim(a)==1 else f'VEC{np.shape(a)[1]}',5126,34962)
        if color is not None:at['COLOR_0']=s.acc(np.clip(color*255+.5,0,255),'VEC4',5121,34962,norm=True)
        if WT is not None:
            i=np.argsort(-WT,1)[:,:4];w=np.take_along_axis(WT,i,1);w=w/np.maximum(w.sum(1,keepdims=True),1e-9);i=np.where(w>0,i,0)
            at['JOINTS_0']=s.acc(i,'VEC4',5121,34962);at['WEIGHTS_0']=s.acc(w,'VEC4',5126,34962)
        TRI=np.asarray(TRI).reshape(-1);pr=dict(attributes=at,indices=s.acc(TRI,'SCALAR',5125 if len(P)>65535 else 5123,34963),material=mat)
        m=dict(name=name,primitives=[pr])
        if morph:
            pr['targets']=[dict(POSITION=s.acc(d,'VEC3',5126,34962,True),NORMAL=s.acc(n,'VEC3',5126,34962)) for d,n in morph.values()]
            m['extras']=dict(targetNames=list(morph));m['weights']=[0]*len(morph)
        s.j['meshes'].append(m);k=dict(name=name,mesh=len(s.j['meshes'])-1)
        if WT is not None:k['skin']=0
        if extra:k['extras']=extra
        i=s.node(**k);s.j['scenes'][0]['nodes'].append(i);return i
    def save(s,fn,extras=None):
        if extras:s.j['asset']['extras']=extras;s.j['scenes'][0]['extras']=extras
        while len(s.b)%4:s.b.append(0)
        s.j['buffers']=[dict(byteLength=len(s.b))];s.j={k:v for k,v in s.j.items() if v!=[]}
        js=json.dumps(s.j,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
        with open(fn,'wb') as f:
            f.write(struct.pack('<III',0x46546C67,2,28+len(js)+len(s.b)));f.write(struct.pack('<II',len(js),0x4E4F534A)+js);f.write(struct.pack('<II',len(s.b),0x004E4942)+bytes(s.b))
def split(F,FT,VT,faces=None):
    """quads with separate uv index -> unique (v,vt) vertices; returns vidx, uv, tris"""
    if faces is not None:F=F[faces];FT=FT[faces]
    k=F.reshape(-1).astype(np.int64)*10**6+FT.reshape(-1);u,inv=np.unique(k,return_inverse=True);inv=inv.reshape(-1,4)
    t=np.concatenate([inv[:,[0,1,2]],inv[:,[0,2,3]]]);a=t.copy();t=t[(a[:,0]!=a[:,1])&(a[:,1]!=a[:,2])&(a[:,0]!=a[:,2])]
    return u//10**6,VT[u%10**6],t
