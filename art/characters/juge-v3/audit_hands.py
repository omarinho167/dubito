import bpy,sys,json,numpy as np
from pathlib import Path
from mathutils.kdtree import KDTree
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
from hand_common import *
mesh=bpy.data.objects['CHR_Juge']; rig=bpy.data.objects['RIG_Juge']
xyz=coordinates(mesh); edges=np.array([e.vertices[:] for e in mesh.data.edges]); masks=regions(mesh,rig)
result={'geometry_sha256':geometry_hash(mesh),'sides':{}}
for side,reg in masks.items():
    ids=np.where(reg['hand'])[0]; pts=xyz[ids]
    distances=[]
    for finger in FINGERS:
        bones=[rig.data.bones[side+finger+part] for part in PARTS]
        distances.append(np.min([segment_dist(pts,np.array(b.head_local),np.array(b.tail_local)) for b in bones],axis=0))
    labels=np.argmin(distances,axis=0)
    stats={'hand_vertices':len(ids),'modified_region_vertices':int(reg['selected'].sum()),'pairs':{},'bones':{}}
    for f in FINGERS:
        stats['bones'][f]=[{'name':side+f+p,'head':list(rig.data.bones[side+f+p].head_local),'tail':list(rig.data.bones[side+f+p].tail_local)} for p in PARTS]
    for cutoff,section in ((.5,'proximal_half'),(1.05,'distal_shafts')):
      shaft_sets=[]
      for fi,f in enumerate(FINGERS):
        b=rig.data.bones[side+f+'Proximal']; a=np.array(b.head_local); axis=np.array(b.tail_local)-a
        t=(pts-a)@axis/(axis@axis)
        shaft_sets.append(ids[(labels==fi)&(t>cutoff)])
      for i,f in enumerate(FINGERS):
        for j,g in enumerate(FINGERS[i+1:],i+1):
            a,b=shaft_sets[i],shaft_sets[j]; kd=KDTree(len(b))
            for n,v in enumerate(b): kd.insert(xyz[v],int(v))
            kd.balance(); near=[kd.find(xyz[v]) for v in a]
            ds=np.array([r[2] for r in near]); order=np.argsort(ds)
            crossing=((np.isin(edges[:,0],a)&np.isin(edges[:,1],b))|(np.isin(edges[:,0],b)&np.isin(edges[:,1],a)))
            stats['pairs'][section+':'+f+'-'+g]={'minimum_gap_mm':float(ds.min()*1000),'shaft_vertices_a':len(a),'shaft_vertices_b':len(b),
                'vertices_within_0_5mm':int(sum(ds<.0005)),'vertices_within_1mm':int(sum(ds<.001)),
                'coincident_vertices_between_shafts':int(sum(ds<1e-6)),'edges_between_shafts':int(crossing.sum()),
                'closest_vertex_pairs':[[int(a[k]),int(near[k][1]),float(ds[k]*1000)] for k in order[:3]]}
    result['sides'][side]=stats
(HERE/'review/hand_geometry.json').write_text(json.dumps(result,indent=2))
print('HAND_GEOMETRY',json.dumps(result),flush=True)
