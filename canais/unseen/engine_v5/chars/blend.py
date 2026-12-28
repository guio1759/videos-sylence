# Blender helpers (bpy headless): Cycles AO bake to vertices, cloth simulation.
import bpy,numpy as np
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.context.scene.render.engine='CYCLES';bpy.context.scene.cycles.device='CPU';bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=2
def tob(V):return np.c_[V[:,0],-V[:,2],V[:,1]]
def fromb(V):return np.c_[V[:,0],V[:,2],-V[:,1]]
def obj(name,V,F):
    m=bpy.data.meshes.new(name);m.from_pydata(tob(np.asarray(V)).tolist(),[],[list(dict.fromkeys(map(int,f))) for f in F]);m.update();o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o);m.shade_smooth();return o
def ao(parts,dist=.10,samples=48,occl=()):
    """parts: {name:(V,F)} -> {name: per-vertex AO}; every part occludes the others"""
    reset();sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=dist;sc.cycles.samples=samples;O={n:obj(n,V,F) for n,(V,F) in parts.items()}
    for i,(V,F) in enumerate(occl):obj('oc%d'%i,V,F)
    R={}
    for n,o in O.items():
        a=o.data.color_attributes.new('ao','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
        bpy.ops.object.bake(type='AO',target='VERTEX_COLORS');d=np.zeros(len(o.data.vertices)*4,np.float32);a=o.data.color_attributes['ao'];a.data.foreach_get('color',d);R[n]=d.reshape(-1,4)[:,0]
    return R
