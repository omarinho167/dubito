"""Fixed geometric hand masks: independent of the skin weights under test. Metres."""
import bpy, numpy as np, hashlib
FINGERS=('Thumb','Index','Middle','Ring','Little')
PARTS=('Proximal','Intermediate','Distal')

def coordinates(mesh):
    a=np.empty(len(mesh.data.vertices)*3); mesh.data.vertices.foreach_get('co',a)
    return a.reshape(-1,3)

def regions(mesh,rig):
    xyz=coordinates(mesh); result={}
    for side in ('Left','Right'):
        wrist=np.array(rig.data.bones[side+'Hand'].head_local)
        elbow=np.array(rig.data.bones[side+'LowerArm'].head_local)
        axis=wrist-elbow; axis/=np.linalg.norm(axis)
        longitudinal=(xyz-wrist)@axis
        radial=np.linalg.norm((xyz-wrist)-longitudinal[:,None]*axis,axis=1)
        selected=(longitudinal>=-.060)&(radial<.15)&(xyz[:,0]*np.sign(wrist[0])>abs(wrist[0])-.09)
        hand=selected&(longitudinal>=-.012)
        blend=np.clip((longitudinal+.060)/.045,0,1); blend=blend*blend*(3-2*blend)
        blend[~selected]=0
        result[side]={'selected':selected,'hand':hand,'blend':blend,'longitudinal':longitudinal}
    return result

def weight_array(mesh):
    w=np.zeros((len(mesh.data.vertices),len(mesh.vertex_groups)))
    for v in mesh.data.vertices:
        for g in v.groups: w[v.index,g.group]=g.weight
    return w

def geometry_hash(mesh):
    h=hashlib.sha256(); h.update(coordinates(mesh).astype('<f4').tobytes())
    h.update(np.array([p.vertices[:] for p in mesh.data.polygons],dtype='<i4').tobytes())
    h.update(np.array([e.vertices[:] for e in mesh.data.edges],dtype='<i4').tobytes())
    h.update(np.array([p.material_index for p in mesh.data.polygons],dtype='<i4').tobytes())
    for uv in mesh.data.uv_layers:
        a=np.empty(len(uv.data)*2,dtype=np.float32); uv.data.foreach_get('uv',a); h.update(a.tobytes())
    return h.hexdigest()

def segment_dist(xyz,a,b):
    axis=b-a; t=np.clip((xyz-a)@axis/(axis@axis),0,1)
    return np.linalg.norm(xyz-a-t[:,None]*axis,axis=1)
