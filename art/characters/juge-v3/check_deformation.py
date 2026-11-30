import bpy,sys,json,numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import poses_juge as P
mesh=bpy.data.objects['CHR_Juge']; me=mesh.data
orig=np.array([v.co[:] for v in me.vertices]); edges=np.array([e.vertices[:] for e in me.edges])
l0=np.linalg.norm(orig[edges[:,0]]-orig[edges[:,1]],axis=1)
out={}
for name in ['main_posee','poing','pointe']:
    P.reset(); P.POSES[name](); bpy.context.view_layer.update()
    ev=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()); deformed=ev.to_mesh()
    xyz=np.array([v.co[:] for v in deformed.vertices]); ev.to_mesh_clear()
    l1=np.linalg.norm(xyz[edges[:,0]]-xyz[edges[:,1]],axis=1)
    groups={g.index:g.name for g in mesh.vertex_groups}
    handids=set(g.index for g in mesh.vertex_groups if g.name.startswith('Left') and any(x in g.name for x in ('Thumb','Index','Middle','Ring','Little','Hand')))
    mask=np.array([any(g.group in handids and g.weight>.5 for g in v.groups) for v in me.vertices])
    select=mask[edges[:,0]]&mask[edges[:,1]]&(l0>.0005)
    ratio=l1/np.maximum(l0,1e-10)
    ix=np.where(select & (ratio>2))[0]; ix=ix[np.argsort(-ratio[ix])]
    out[name]={'edges_stretched_over_2x':len(ix),'max_ratio':float(ratio[select].max()),'examples':[]}
    for i in ix[:12]:
        out[name]['examples'].append({'original_m':float(l0[i]),'deformed_m':float(l1[i]),'ratio':float(ratio[i]),'vertices':[{'id':int(v),'rest':orig[v].tolist(),'weights':{groups[g.group]:g.weight for g in me.vertices[v].groups}} for v in edges[i]]})
(HERE/'review/deformation.json').write_text(json.dumps(out,indent=2))
print({k:{a:b for a,b in v.items() if a!='examples'} for k,v in out.items()})
# Neutral material removes normal-texture shading as a cause of the visible folds.
P.reset(); P.pose_poing(); cam=P.setup_render()
for mat in mesh.data.materials:
    bs=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    for lk in list(bs.inputs['Normal'].links): mat.node_tree.links.remove(lk)
g=P.rig.matrix_world@P.pb['LeftMiddleProximal'].head
P.shoot(cam,'poing_sans_normal',(g.x-.25,g.y-.45,g.z+.25),tuple(g),50)
