"""Both hands, all D-110 poses, fixed rest masks, threshold >1.5, rest edges >0.5 mm.
JUGE_BLEND chooses input; JUGE_METHOD chooses output directory. No rendering side effect.
"""
import bpy, sys, os, json, numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import poses_juge as P
from hand_common import coordinates,regions

def run():
    mesh=bpy.data.objects['CHR_Juge']; orig=coordinates(mesh)
    edges=np.array([e.vertices[:] for e in mesh.data.edges])
    l0=np.linalg.norm(orig[edges[:,0]]-orig[edges[:,1]],axis=1)
    masks=regions(mesh,P.rig); out={}
    for name in P.POSES:
        P.reset(); P.POSES[name](); bpy.context.view_layer.update()
        ev=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()); deformed=ev.to_mesh()
        a=np.empty(len(deformed.vertices)*3); deformed.vertices.foreach_get('co',a)
        xyz=a.reshape(-1,3); ev.to_mesh_clear()
        l1=np.linalg.norm(xyz[edges[:,0]]-xyz[edges[:,1]],axis=1)
        ratio=l1/np.maximum(l0,1e-10); out[name]={}
        for side,region in masks.items():
            mask=region['hand']
            select=(mask[edges[:,0]]|mask[edges[:,1]])&(l0>.0005)
            ix=np.where(select & (ratio>1.5))[0]; ix=ix[np.argsort(-ratio[ix])]
            out[name][side]={'tested_edges':int(select.sum()),'edges_stretched_over_1_5x':len(ix),
                             'edges_stretched_over_2x':int(np.sum(select&(ratio>2))),
                             'max_ratio':float(ratio[select].max()),'examples':[]}
            for i in ix[:10]:
                out[name][side]['examples'].append({'edge':int(i),'original_m':float(l0[i]),
                    'deformed_m':float(l1[i]),'ratio':float(ratio[i]),
                    'vertices':[{'id':int(v),'rest':orig[v].tolist(),'weights':{mesh.vertex_groups[g.group].name:g.weight for g in mesh.data.vertices[v].groups}} for v in edges[i]]})
    P.reset(); bpy.context.view_layer.update()
    output=HERE/'review'/os.environ.get('JUGE_METHOD','baseline'); output.mkdir(exist_ok=True,parents=True)
    (output/'deformation.json').write_text(json.dumps(out,indent=2))
    summary={p:{s:{k:v for k,v in d.items() if k!='examples'} for s,d in sides.items()} for p,sides in out.items()}
    print('DEFORMATION',json.dumps(summary),flush=True)
    passed=all(d['edges_stretched_over_1_5x']==0 for sides in out.values() for d in sides.values())
    print('CRITERION_PASS',passed,flush=True)
    return out,passed
if __name__=='__main__': run()
