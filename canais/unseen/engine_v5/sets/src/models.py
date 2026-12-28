# CC0 Poly Haven models -> decimated, re-oriented, retinted; textures to ../tex/m_*.jpg
import sys,json,os;sys.path.insert(0,'py');from kit import *
from PIL import Image
def load(n,tris,pick=None):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'models/{n}/{n}.gltf');O=[o for o in bpy.context.scene.objects if o.type=='MESH' and (pick is None or any(p in o.name for p in pick))]
    tot=sum(len(o.data.loop_triangles) or (o.data.calc_loop_triangles() or len(o.data.loop_triangles)) for o in O);res={}
    for o in O:
        k=min(1,tris/max(tot,1))
        w=o.modifiers.new('w','WELD');w.merge_threshold=1e-5
        if k<1:m=o.modifiers.new('d','DECIMATE');m.ratio=k;m.use_collapse_triangulate=True
        dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();M=np.array(o.matrix_world)
        V=np.array([v.co[:] for v in me.vertices])@M[:3,:3].T+M[:3,3];V=V[:,[0,2,1]]*[1,1,-1];UV=np.array([d.uv[:] for d in me.uv_layers[0].data]);
        for mi,ms in enumerate(o.data.materials):
            T=[t for t in me.loop_triangles if t.material_index==mi]
            if not T:continue
            L=np.array([t.loops[:] for t in T]);I=np.array([t.vertices[:] for t in T]);p=Part(V[I.ravel()],np.arange(I.size).reshape(-1,3),UV[L.ravel()],ms.name);p.uvraw=1;res.setdefault(ms.name,[]).append(p)
    j=json.load(open(f'models/{n}/{n}.gltf'));tx={}
    for m in j['materials']:
        pb=m.get('pbrMetallicRoughness',{});g=lambda d:j['images'][j['textures'][d['index']]['source']]['uri'] if d else None;tx[m['name']]=(g(pb.get('baseColorTexture')),g(m.get('normalTexture')),g(pb.get('metallicRoughnessTexture')))
    return res,tx,n
def tex(tx,n,out,s,sat=1,gain=1,tint=(1,1,1),con=1):
    d=f'models/{n}/';a=np.asarray(Image.open(d+tx[0]).convert('RGB').resize((s,s),3)).astype(float)/255;l=(a@[.3,.59,.11])[...,None];a=(l*(1-sat)+a*sat);a=((a-a.mean())*con+a.mean())*gain*np.array(tint);Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(f'../tex/m_{out}_c.jpg',quality=88)
    N=np.asarray(Image.open(d+tx[1]).convert('RGB').resize((s,s),3)).copy() if tx[1] else np.full((s,s,3),(128,128,255),np.uint8);r=np.asarray(Image.open(d+tx[2]).convert('RGB').resize((s,s),3))[...,1] if tx[2] else 160;N[...,2]=r;Image.fromarray(N).save(f'../tex/m_{out}_n.jpg',quality=88)
K=Kit()
def go(n,out,tris,T=lambda P:P,size=512,pick=None,mats=None,metal=0,aod=.15,floor=None,half=0,**kw):
    res,tx,_=load(n,tris,pick);parts=[]
    if half:
        for L in res.values():
            for p in L:c=p.P[p.F].mean(1);print([round(x,2) for x in(c[:,0].min(),c[:,0].max())]);p.F=p.F[c[:,0]*half>0]
            for p in L:u,iv=np.unique(p.F,return_inverse=True);p.P=p.P[u];p.UV=p.UV[u];p.col=p.col[u];p.F=iv.reshape(-1,3)
            L[:]=[p for p in L if len(p.F)]
    allP=np.concatenate([p.P for L in res.values() for p in L]);lo,hi=allP.min(0),allP.max(0);print(out,'bbox',np.round(lo,3),np.round(hi,3))
    for i,(m,L) in enumerate(res.items()):
        o=(mats or {}).get(m)
        if o=='skip':continue
        if tx.get(m) and tx[m][0]:
            tn=out+(str(i) if i else '');tex(tx[m],n,tn,size,**kw);mt=f'm_{tn}|ffffff||{metal}|1||1'
        else:mt='plate|8a97a0|.1|0|0||1'
        if isinstance(o,str):mt=o
        for p in L:p.mat=mt;p.P=T((p.P,lo,hi));p.keep=1;p.UV[:,1]=1-p.UV[:,1];parts.append(p)
    # fix winding if transform mirrored: none does
    K.add(out,parts,aod,24,floor)
def base(s=1,M=None,c='floor',o=(0,0,0)):
    def f(a):
        P,lo,hi=a;ce=(lo+hi)/2;ce[1]=lo[1] if c=='floor' else ce[1];Q=(P-ce)*s;return (Q@M.T if M is not None else Q)+np.array(o)
    return f
go('Lantern_01','lantern',7000,lambda a:base(1.0,None)(a)-[0,.30,0] if 0 else base(1.0)(a),pick=None,metal=.6)
go('dead_tree_trunk','drift1',3600,base(1),1024,aod=.4,floor=0,sat=.35,gain=1.15,con=.9)
go('dead_tree_trunk_02','drift2',4200,base(1),1024,aod=.4,floor=0,sat=.35,gain=1.1,con=.9)
go('dead_quiver_branch_01','branch',1600,base(1),512,aod=.2,sat=.3,gain=1.0)
go('boulder_01','rock1',2200,base(1),1024,aod=.5,floor=0,sat=.4,gain=.8)
go('namaqualand_boulder_05','rock2',2000,base(1),1024,aod=.5,floor=0,sat=.35,gain=.62)
go('vintage_binocular','field_glasses',5000,base(1,None,'c'),512,metal=.4)
go('vintage_suitcase','suitcase',6000,lambda a:base(1)(a),1024,sat=.25,gain=1.15,tint=(1.25,.95,.68),half=1)
go('wine_barrel_01','barrel',5000,base(1),1024,aod=.3,floor=0,sat=.7,gain=.95)
go('wooden_bucket_01','bucket',3500,base(1),512)
go('wooden_crate_01','chest',5000,base(1),1024,sat=.6,gain=1.0,floor=0)
go('wooden_crate_02','chest2',4600,base(1),1024,sat=.55,gain=.95,floor=0)
go('wooden_stool_01','stool',3500,base(1),512,floor=0,sat=.5,gain=.9)
go('oil_tin','oil_tin',1600,base(1),512,metal=.4)
go('wicker_basket_01','basket',6000,base(1),512,sat=.7)
go('book_encyclopedia_set_01','books',5200,base(1),1024,sat=.7,gain=.85)
#go('modular_wooden_pier','pier',16000,base(1),1024,sat=.7,aod=.6)
go('brass_pot_01','lid_pot',2400,base(1),512,metal=.6,sat=.15,gain=.55)
K.save('../out/models.glb')
